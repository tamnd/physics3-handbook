"""B1, Chapter 1, fig:kck-step-error. The error of a computed free kick against the step, on logarithmic axes. The
kick is the football of the text at 25 m/s, 17 degrees up, with C_D = C_L = 0.25 and spin about a vertical axis. The
error is the distance between the position at t = 1 s computed with the step h and with RK4 at h = 1e-4 s, for the
Euler method and for RK4. Halving the step halves the Euler error and divides the RK4 error by about 16. The asserts
check the numbers that the text quotes."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, euler_step, kick_rhs, rk4_step, start  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, CD, _ = BALLS["football"]
F = kick_rhs(M, D, CD, 0.25)
U0 = start(25.0, 17.0)
HS = [0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625]


def at_one(step, h):
    u = U0.copy()
    for _ in range(round(1 / h)):
        u = step(F, u, h)
    return u


REF = at_one(rk4_step, 1e-4)
ERR = {name: [float(np.linalg.norm(at_one(st, h)[:3] - REF[:3])) for h in HS]
       for name, st in (("Euler", euler_step), ("RK4", rk4_step))}
RATIO_RK = [ERR["RK4"][k] / ERR["RK4"][k + 1] for k in range(len(HS) - 1)]
RATIO_EU = [ERR["Euler"][k] / ERR["Euler"][k + 1] for k in range(len(HS) - 1)]
assert all(14 < r < 17 for r in RATIO_RK[1:]), RATIO_RK
assert all(1.8 < r < 2.3 for r in RATIO_EU), RATIO_EU
assert abs(REF[0] - 20.45) < 0.005 and abs(REF[1] - 2.88) < 0.005, REF     # after 1 s: 20.45 m on, 2.88 m aside
assert abs(ERR["Euler"][1] - 0.533) < 0.0005 and abs(ERR["RK4"][1] - 1.85e-6) < 0.005e-6, ERR      # h = 0.1 s
assert abs(ERR["Euler"][0] - 1.09) < 0.005 and abs(ERR["RK4"][0] - 3.0e-5) < 0.05e-5, ERR        # h = 0.2 s

ALT = ("A graph on logarithmic axes of the error of the position after 1 second, in metres, from 10 to the minus 11 "
       "to 1, against the time step in seconds, from 0.005 to 0.25. Two lines of points fall to the left. The Euler "
       "points fall slowly, with slope 1, from about 1 metre at 0.2 seconds to about 3 centimetres at the smallest "
       "step. The RK4 points fall with slope 4, from about 3 hundredths of a millimetre to about 3 times 10 to the "
       "minus 11 metres.")

LX = (math.log10(0.005), math.log10(0.25))


@figure("b1-01-step-error", size=(4.4, 2.6), aspect="auto", alt=ALT)
def step_error(c):
    ph.plot_frame(c, LX[0], LX[1], -11, 0.5, x="h", xunit="s", y=r"\text{error}", yunit="m",
                  xticks=[math.log10(t) for t in (0.01, 0.1)], xticklabels=["0.01", "0.1"],
                  yticks=[-10, -8, -6, -4, -2, 0], yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for name, col, pos in (("Euler", "series1", "above"), ("RK4", "series2", "below right")):
        pts = [(math.log10(h), math.log10(e)) for h, e in zip(HS, ERR[name])]
        c.polyline(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col)
        c.text(pts[1], name, pos=pos, color=col)
