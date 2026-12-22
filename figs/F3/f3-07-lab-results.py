"""F3, Chapter 7, fig:lsi-lab-results. The simulated readings of @lab:lsi-two-routes and the work of gravity.

The readings are those of the table of the lab: three readings at the foot A (0, 6 and 22 min), the steps with the
marks S1 to S3 and the top B (1 to 4 min), and the path with P1 to P4 and B (8 to 16 min). The drift of the weather is
the line through the first and the last reading at A, (100907.0 - 100900.3)/22 = 0.305 Pa per minute (asserted), and
the middle reading at A lies 0.1 Pa off it (asserted). The heights h = -(p - p_A)/(rho g) with rho = 1.147 kg/m^3 and
g = 9.80665 m/s^2 are those of the table (asserted): the top at 23.96 m by the steps and 24.03 m by the path. The work
of gravity on a walker of 60 kg, -m g h, is -14.10 kJ and -14.14 kJ (asserted). Each height has the uncertainty
sqrt(2) 0.8 Pa / (rho g) = 0.10 m, and each work 0.06 kJ (asserted). (a) The pressure as read against the time, with
the drift line through the readings at A. (b) The work of gravity at each stop against the length walked from A.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.80665
RHO = 1.147
M = 60.0
SIG = 0.8                                                       # Pa, the error of each mean
T = np.array([0, 1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 22.0])      # min
S = np.array([0, 15.5, 31.0, 46.5, 62.0, 0, 72, 144, 216, 288, 360, 0])   # m along the route
P = np.array([100900.3, 100833.5, 100765.9, 100697.4, 100632.0, 100902.2, 100845.7, 100796.6, 100810.5, 100724.5,
              100634.9, 100907.0])
IA, IS, IP = [0, 5, 11], [0, 1, 2, 3, 4], [5, 6, 7, 8, 9, 10]
DRIFT = (P[-1] - P[0]) / 22.0
PC = np.round(P - DRIFT * T, 1)
H = -(PC - P[0]) / (RHO * G)
assert round(DRIFT, 3) == 0.305 and round(PC[5] - P[0], 1) == 0.1
assert np.allclose(PC, (100900.3, 100833.2, 100765.3, 100696.5, 100630.8, 100900.4, 100843.3, 100793.6, 100806.8,
                        100720.2, 100630.0, 100900.3))
assert np.allclose(np.round(H, 2), (0, 5.97, 12.00, 18.12, 23.96, -0.01, 5.07, 9.49, 8.31, 16.01, 24.03, 0))
W = -M * G * H / 1000
assert round(W[4], 2) == -14.10 and round(W[10], 2) == -14.14
UH = np.sqrt(2) * SIG / (RHO * G)
UW = M * G * UH / 1000
assert round(UH, 2) == 0.10 and round(UW, 2) == 0.06
assert round(P[0] + DRIFT * 4 - P[4]) == 270 and round(P[0] + DRIFT * 16 - P[10]) == 270

ALT = ("Simulated readings, two graphs. (a) The pressure as read, in pascals from 100600 to 100950, against the time "
       "in minutes from 0 to 22. Three hollow dots at the foot A, at 0, 6 and 22 minutes, lie on a dashed line that "
       "rises slowly, the drift of the weather. The readings on the steps fall in four minutes to the top B, and the "
       "readings on the path fall more slowly from 6 to 16 minutes to the same depth, with one small rise on the way. "
       "Both readings at B are about 270 pascals below the dashed line. (b) The work of gravity in kilojoules, from "
       "0 down to minus 15, against the length walked in metres, from 0 to 360. The points of the steps, in ink, "
       "fall steeply and end at minus 14.10 kilojoules after 62 metres. The points of the path, in the accent colour, "
       "fall slowly, rise a little once, and end at minus 14.14 kilojoules after 360 metres. A dashed line at minus "
       "14.1 kilojoules passes through both ends.")


@figure("f3-07-lab-results", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0, 23), (100600, 100950), box=(0, 0, 2.7, 2.3))
    f.axes("t", "p", "min", "Pa", xticks=[0, 4, 8, 12, 16, 20], yticks=[100600, 100700, 100800, 100900],
           yticklabels=["100600", "100700", "100800", "100900"], over=0.25)
    f.curve(lambda t: P[0] + DRIFT * t, 0, 23, color="muted", width=style.CONSTR, dash="dashed")
    f.curve((T[IS], P[IS]), color="ink", width=style.CURVE)
    f.curve((T[IP], P[IP]), color="accent", width=style.CURVE)
    for i in IS[1:]:
        f.point(T[i], P[i], color="ink")
    for i in IP[1:]:
        f.point(T[i], P[i], color="accent")
    for i in IA:
        f.point(T[i], P[i], hollow=True, r=2.2)
    a.label(f(22, P[-1]), "A", pos="above", math=False, size="footnotesize", gap=3)
    a.label(f(4, P[4]), "B", pos="right", math=False, size="footnotesize", gap=3)
    a.label(f(16, P[10]), "B", pos="right", math=False, size="footnotesize", gap=3)
    a.text(f(3.6, 100705), "steps", pos="right", size="footnotesize", halo=True)
    a.text(f(12.4, 100830), "path", pos="above", size="footnotesize", color="accent", halo=True)
    a.text(f(19.5, 100760), "simulated", pos="center", size="footnotesize", gap=0)
    a.text(f(19.5, 100725), "readings", pos="center", size="footnotesize", gap=0)
    a.caption = "the pressure as read"

    g = ph.Frame(b, (0, 380), (-15, 0), box=(0, 0, 3.0, 2.3))
    g.axes("s", "W", "m", "kJ", xticks=[0, 100, 200, 300], yticks=[-15, -10, -5, 0], over=0.25)
    b.path([g(0, W[10]), g(380, W[10])], color="muted", width=style.CONSTR, dash="dashed")
    g.curve((S[IS], W[IS]), color="ink", width=style.CONSTR)
    g.curve((S[IP], W[IP]), color="accent", width=style.CONSTR)
    g.errorbars(S[IS], W[IS], yerr=UW, cap=0, r=2.0, color="ink")
    g.errorbars(S[IP], W[IP], yerr=UW, cap=0, r=2.0, color="accent")
    b.label(g(200, W[10]), r"-14.1\,\mathrm{kJ}", pos="above", size="footnotesize", gap=3)
    b.text(g(70, -9), "steps", pos="right", size="footnotesize", halo=True)
    b.text(g(170, -6.4), "path", pos="right", size="footnotesize", color="accent", halo=True)
    b.caption = "the work of gravity"
