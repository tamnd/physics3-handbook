"""M2, Chapter 7, fig:trw-exr-pulse, for exr:trw-pulse-points.

A pulse on a rope of 0.050 kg/m at 20 N (v = 20 m/s, Z = 1.0 kg/s), moving to the right, at one instant: a crest of
3.0 cm at x = 1.10 m, with a long back (a Gaussian of half-width WB) and a short front (half-width WF). The lines touch
the rope at the points of steepest slope: P_1 on the back with the slope +0.050, P_3 on the front with the slope
-0.10. The widths are chosen so that these are the largest slopes: H sqrt(2/e)/w = slope. P_2 is the crest. The grid
is 0.10 m by 1 cm, drawn square. Answers: w = -v y_x = -1.0, 0, +2.0 m/s; u = F_T y_x^2 = 0.050, 0, 0.20 J/m;
P = 1.0, 0, 4.0 W.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

X0, X1, Y0, Y1 = 0.0, 1.8, -1, 4            # m and cm
K = 0.1                                     # m of drawing for 1 cm of height
XC, HP = 1.1, 0.030                         # m
S1, S3 = 0.050, -0.10                       # the slopes at P_1 and P_3
WB = HP * math.sqrt(2 / math.e) / S1
WF = HP * math.sqrt(2 / math.e) / -S3


def y(x):
    x = np.asarray(x, float)
    w = np.where(x < XC, WB, WF)
    return HP * np.exp(-((x - XC) / w) ** 2)


P1 = XC - WB / math.sqrt(2)
P3 = XC + WF / math.sqrt(2)
assert abs((y(P1 + 1e-6) - y(P1 - 1e-6)) / 2e-6 - S1) < 1e-6
assert abs((y(P3 + 1e-6) - y(P3 - 1e-6)) / 2e-6 - S3) < 1e-6
assert X0 < XC - 2.1 * WB and XC + 2.5 * WF < X1, (WB, WF)

ALT = ("A grid of squares, 0.1 metres wide and 1 centimetre high, from 0 to 1.8 metres and from minus 1 to 4 "
       "centimetres. A smooth pulse 3 centimetres high has its crest at 1.1 metres. Its left side rises slowly over "
       "about 1 metre, and its right side falls steeply over about 0.5 metres. An arrow shows that it moves to "
       "the right. Three dots mark P1 on the slow side, P2 at the crest and P3 on the steep side. Straight lines "
       "touch the pulse at P1 and at P3.")


@figure("m2-07-exr-pulse", size=(FULL, 2.0), alt=ALT)
def pulse(c):
    c.view(X0 - 0.12, X1 + 0.08, K * Y0 - 0.2, K * Y1 + 0.12)
    for i in range(round((X1 - X0) / 0.1) + 1):
        x = X0 + 0.1 * i
        c.segment((x, K * Y0), (x, K * Y1), color="light", width=style.GRID)
    for j in range(Y0, Y1 + 1):
        c.segment((X0, K * j), (X1, K * j), color="light", width=style.GRID)
    for x in np.arange(0, 1.81, 0.2):
        c.label((x, K * Y0), f"{x:.1f}".replace("0.0", "0"), pos="below", gap=2, size="footnotesize")
    c.label((X1, K * Y0 - 0.1), "x\\ (\\mathrm{m})", pos="below left", gap=2)
    for j in (0, 1, 2, 3):
        c.label((X0, K * j), f"{j}", pos="left", gap=2, size="footnotesize")
    c.label((X0, K * Y1), "y\\ (\\mathrm{cm})", pos="above", gap=2)
    xs = np.linspace(X0, X1, 500)
    c.path([(x, 100 * K * float(y(x))) for x in xs], color="ink", width=1.2)
    for p, s, d in ((P1, S1, 0.25), (P3, S3, 0.15)):
        yp = 100 * K * float(y(p))
        c.segment((p - d, yp - 100 * K * s * d), (p + d, yp + 100 * K * s * d), color="accent", width=style.CTRL)
    for p, name, pos in ((P1, "P_1", "above left"), (XC, "P_2", "above"), (P3, "P_3", "above right")):
        c.point((p, 100 * K * float(y(p))), r=2.0, color="ink")
        c.label((p, 100 * K * float(y(p))), name, pos=pos, gap=3)
    c.arrow((1.4, K * 3.2), (1.7, K * 3.2), label="v", pos="above")
