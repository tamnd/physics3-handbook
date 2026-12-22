"""F3, Chapter 6, fig:dvc-predict. The three flows of the Predict, each with a paddle wheel at P.

The flows of exr:dvc-predict-check: (a) v = (u0 + s x) y-hat with u0 = 1.0 m/s and s = 0.20 1/s, P at x = 1.0 m;
(b) the vortex of eq:dvc-vortex with Gamma = 2.0 m^2/s; (c) the rigid rotation with Omega = 0.50 rad/s; in (b) and
(c) P is 1.0 m from the centre. The speeds at P are 1.2, 0.318 and 0.50 m/s (asserted). Each panel has its own scale
of arrows, so that the change of the speed shows in each.
"""

import math

import numpy as np
from _f3_06 import arrow_grid, paddle, rigid, vortex

from phb.figlib import FULL, figure

U0, S, GAMMA, OM = 1.0, 0.20, 2.0, 0.50


def fa(x, y):
    return np.array([0.0, U0 + S * x])


def fb(x, y):
    return vortex(x, y, GAMMA)


def fc(x, y):
    return rigid(x, y, OM)


assert abs(fa(1.0, 0.0)[1] - 1.2) < 1e-12
assert abs(math.hypot(*fb(1.0, 0.0)) - 0.318) < 5e-4 and abs(math.hypot(*fc(1.0, 0.0)) - 0.50) < 1e-12

ALT = ("Three square panels of arrows. (a) Every arrow points straight up; the arrows are shorter at the left and "
       "longer at the right. (b) The arrows go round the centre counterclockwise; they are long near the centre and "
       "short far from it. (c) The arrows go round the centre counterclockwise; they are short near the centre and "
       "long far from it. In each panel a small paddle wheel sits at a point P, one metre to the right of the "
       "middle.")

G = np.arange(-1.5, 1.51, 0.5)


@figure("f3-06-predict", size=(FULL, 1.9), panels=3, alt=ALT)
def predict(a, b, c):
    for k, (cv, f, sc, cap, mid) in enumerate(((a, fa, 0.30, 0.45, (0.0, 0.0)), (b, fb, 0.75, 0.45, (0.0, 0.0)),
                                              (c, fc, 0.55, 0.45, (0.0, 0.0)))):
        cv.view(-1.8, 1.8, -1.8, 1.8)
        cv.rounded_rect(-1.8, -1.8, 1.8, 1.8, 0.1, color="muted", width=0.4)
        skip = lambda x, y: (math.hypot(x - 1.0, y) < 0.3 or (k > 0 and math.hypot(x, y) < 0.3))
        arrow_grid(cv, f, G, G, scale=sc, cap=cap, skip=skip)
        if k > 0:
            cv.point(mid, r=1.4)
        paddle(cv, (1.0, 0.0), 0.2, angle=20.0)
        cv.label((1.0, 0.0), "P", pos="below right", gap=6)
        cv.caption = ""
    a.caption = ""
