"""M2, Chapter 2, fig:dmp-lab-air. The fit of the simulated run in air (_m2_02_lab). Not a measurement.

(a) ln(A/mm) against t for the 101 maxima, with the weighted straight line (errors SIG/A): slope -2.544e-3 1/s, so
gamma = 5.09e-3 1/s and Q = omega0/gamma = 615. (b) The residuals, ln A minus the line, in thousandths: the small
dots are the single swings, the large dots the means of the ten swings 0 to 9, 10 to 19, and so on (the last mean
has swings 90 to 100). The means are positive at both ends and negative in the middle: the bow of quadratic drag,
which takes a larger fraction of a large swing. chi^2 = 180 for 99 degrees of freedom.
"""

import numpy as np
from _m2_02_lab import FIT_AIR, RES_AIR, A, T_S

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MEANS_T = [T_S[k:k + 10].mean() if k < 90 else T_S[90:].mean() for k in range(0, 100, 10)]
MEANS_R = [RES_AIR[k:k + 10].mean() if k < 90 else RES_AIR[90:].mean() for k in range(0, 100, 10)]
assert MEANS_R[0] > 0 and MEANS_R[-1] > 0 and min(MEANS_R[3:7]) < 0
assert np.all(np.abs(RES_AIR) < 0.04)

ALT = ("Simulated readings. (a) A graph of the natural logarithm of the amplitude in millimetres, from 4.4 to 5.1, "
       "against time in seconds, from 0 to 210. The 101 dots lie close to a falling straight line, from about 5.0 "
       "at the start to about 4.5 at 200 seconds. (b) A graph of the residuals in thousandths, from minus 40 to 40, "
       "against the same time. Small dots scatter about zero. Larger dots, the means of ten swings, lie above zero "
       "at the start and at the end and below zero in the middle, so they form a shallow bow.")


@figure("m2-02-lab-air", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def lab_air(a, b):
    f = ph.Frame(a, (0, 210), (4.4, 5.1), box=(0, 0, 3.0, 2.0))
    f.axes("t", r"\ln(A/\mathrm{mm})", "s", "", xticks=[0, 50, 100, 150, 200], yticks=[4.4, 4.6, 4.8, 5.0],
           over=0.15)
    f.fit_line(FIT_AIR, 0, 205, color="muted", width=style.CTRL)
    for t, x in zip(T_S, np.log(A), strict=True):
        f.point(t, x, color="accent", r=1.1)
    a.label(f(120, FIT_AIR(120)), r"\text{slope } {-\gamma/2}", pos="above right", gap=6)
    a.caption = r"$\ln A$ and the line"
    g = ph.Frame(b, (0, 210), (-40, 40), box=(0, 0, 3.0, 2.0))
    g.axes("t", r"\text{residual} \times 1000", "s", "", xticks=[0, 50, 100, 150, 200],
           yticks=[-40, -20, 0, 20, 40], over=0.15)
    b.segment(g(0, 0), g(210, 0), color="muted", width=style.CTRL)
    for t, r in zip(T_S, RES_AIR * 1000, strict=True):
        g.point(t, r, color="accent", r=0.9)
    for t, r in zip(MEANS_T, MEANS_R, strict=True):
        g.point(t, r * 1000, color="ink", r=2.3)
    b.caption = "the residuals"
