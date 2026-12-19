"""M1, Chapter 12, fig:exr-hyperbola-turn. A hyperbolic orbit turns the path of the body by the angle delta.

The orbit r = p / (1 + e cos theta) with e = 1.5 and p = 1, the focus F at the origin and the periapsis on +x. Far
away the body moves along the two asymptotes, which meet at the centre of the hyperbola, at the distance a e from F
with a = p / (e^2 - 1). The angle between the incoming and the outgoing directions of motion is the turn delta =
2 arcsin(1/e) = 83.6 degrees (@exr:hyperbola-turn). The program checks delta from the two asymptote directions.
"""

import math

import numpy as np
from _m1_12 import conic

from phb.figlib import HALF, figure, style

E, P = 1.5, 1.0
A = P / (E * E - 1)
C = np.array([P / (1 + E) + A, 0.0])                                      # the centre: periapsis plus a
TH = math.acos(-1 / E)                                                    # theta_infinity
V_IN = -np.array([math.cos(-TH), math.sin(-TH)])                          # direction of motion far before
V_OUT = np.array([math.cos(TH), math.sin(TH)])                            # direction of motion far after
DELTA = math.degrees(math.acos(float(V_IN @ V_OUT)))
assert abs(DELTA - 2 * math.degrees(math.asin(1 / E))) < 1e-9 and abs(DELTA - 83.62) < 0.01
assert abs(C[0] - A * E) < 1e-12                                          # the focus is at a e from the centre

ALT = ("One branch of a hyperbola that opens to the left and bends around a focus F inside it. Two dashed straight lines, the "
       "asymptotes, cross at a point to the right of F. The body comes in from the lower left along one asymptote "
       "and leaves toward the upper left along the other. An angle mark delta at the crossing shows how far the "
       "direction of motion turns.")


@figure("m1-12-exr-hyperbola-turn", size=(HALF, 2.4), alt=ALT)
def hyperbola_turn(c):
    c.view(-2.3, 2.0, -2.1, 2.1)
    pts = conic(P, E, rmax=4.0)
    pts = pts[(np.abs(pts[:, 1]) < 2.05) & (pts[:, 0] > -2.25)]
    c.path(pts, color="accent", width=style.CURVE)
    L = 3.0
    c.segment(C + 0.9 * V_IN, C - L * V_IN, color="muted", width=style.CTRL, dash="dashed")
    c.segment(C - 0.3 * V_OUT, C + L * V_OUT, color="muted", width=style.CTRL, dash="dashed")
    k_in = int(len(pts) * 0.12)
    k_out = int(len(pts) * 0.88)
    c.arrow(pts[k_in], pts[k_in + 4], width=style.CURVE, color="accent")
    c.arrow(pts[k_out], pts[k_out + 4], width=style.CURVE, color="accent")
    c.angle(C, C + V_IN, C + V_OUT, label=r"\delta", r=14)
    c.point((0, 0), r=2.4)
    c.label((0, 0), "F", pos="left")
    c.point((P / (1 + E), 0), r=1.8)
