"""E3, Chapter 2, fig:rfr-prism (eq:rfr-deviation). A ray through a glass prism (n = 1.52) of apex angle A = 60 degrees.
It meets the first face at theta_1 = 45 degrees, so theta_2 = 27.7, theta_3 = A - theta_2 = 32.3, theta_4 = 54.3 and
the deviation delta = theta_1 + theta_4 - A = 39.3 degrees (asserted). The normals are dashed.
"""

import math

import numpy as np

from _e3_02 import N_GLASS, PRISM_A, W, deviation, glass, mark, ray, snell, unit
from phb.figlib import figure, style

TH1 = 45.0
TH2 = snell(TH1, 1.0, N_GLASS)
TH3 = PRISM_A - TH2
TH4 = snell(TH3, N_GLASS, 1.0)
DEV = deviation(TH1)
assert [round(v, 1) for v in (TH2, TH3, TH4, DEV)] == [27.7, 32.3, 54.3, 39.3]

APEX = np.array([0.0, 3.0])
SIDE = 3.6
LEFT = APEX + SIDE * unit(270 - PRISM_A / 2)
RIGHT = APEX + SIDE * unit(270 + PRISM_A / 2)
NL = unit(180 - PRISM_A / 2)             # outward normal of the left face
NR = unit(PRISM_A / 2)                   # outward normal of the right face
D_IN = unit(-PRISM_A / 2 + TH1)          # the incident ray, TH1 from the inward normal of the left face
D_GLASS = unit(-PRISM_A / 2 + TH2)
D_OUT = unit(PRISM_A / 2 - TH4)


def hit(p, d, a, b):
    """The point where the line p + s d meets the line through a and b."""
    m = np.array([d, a - b]).T
    s, _ = np.linalg.solve(m, a - p)
    return p + s * d


E = APEX + 0.5 * (LEFT - APEX)
X = hit(E, D_GLASS, APEX, RIGHT)
START = E - 2.2 * D_IN
END = X + 2.4 * D_OUT
K = hit(E, D_IN, X, X + D_OUT)
assert abs(math.degrees(math.acos(float(np.dot(D_IN, D_OUT)))) - DEV) < 1e-6
assert abs(float(np.dot(D_GLASS, NR)) - math.cos(math.radians(TH3))) < 1e-9

ALT = ("A triangular glass prism with its apex at the top, shaded. A ray comes from the left, rising a little, and "
       "meets the left face at the angle theta 1 from the normal. In the glass it goes on at theta 2, bent towards the "
       "base. It meets the right face at theta 3 and leaves at theta 4, bent down again. The normals at the two faces "
       "are dashed. Dotted lines continue the incident ray forward and the ray that leaves backward. The angle where "
       "they meet is the deviation delta. The apex angle is A.")


@figure("e3-02-prism", size=(W(0.8), 2.4), alt=ALT)
def prism(c):
    glass(c, [APEX, LEFT, RIGHT])
    c.polygon([APEX, LEFT, RIGHT], color="ink", width=style.VECTOR)
    for p, n in ((E, NL), (X, NR)):
        c.segment(p + 0.9 * n, p - 1.0 * n, color="muted", width=style.CTRL, dash="dashed")
    c.segment(E, K + 0.9 * D_IN, color="muted", width=style.CTRL, dash="dotted")
    c.segment(X, K, color="muted", width=style.CTRL, dash="dotted")
    ray(c, START, E, width=style.VECTOR)
    ray(c, E, X, width=style.VECTOR)
    ray(c, X, END, width=style.VECTOR)
    mark(c, E, E + NL, START, r"\theta_1", r=24)
    mark(c, E, E - NL, X, r"\theta_2", r=28)
    mark(c, X, X - NR, E, r"\theta_3", r=28)
    mark(c, X, X + NR, END, r"\theta_4", r=24)
    mark(c, K, K + D_IN, K + D_OUT, r"\delta", r=30)
    mark(c, APEX, LEFT, RIGHT, "A", r=16)
