"""F3, Chapter 1, fig:vec-cross-parallelogram. a and b in the xy plane, their parallelogram and their cross products.

a = (1.5, 0.3, 0) and b = (0.5, 1.2, 0). The parallelogram has the area a b sin(theta) = |a_x b_y - a_y b_x| = 1.65
(asserted), and a x b = (0, 0, 1.65) is drawn at the scale of a and b, so its length is the area. b x a = -a x b,
dashed. The moving figure cross-drag lets the reader drag the tips of a and b.
"""

import math

import numpy as np

from phb.figlib import figure, style

A = np.array([1.5, 0.3, 0.0])
B = np.array([0.5, 1.2, 0.0])
AXB = np.cross(A, B)
TH = math.acos(A @ B / (np.linalg.norm(A) * np.linalg.norm(B)))
AREA = np.linalg.norm(A) * np.linalg.norm(B) * math.sin(TH)
assert np.allclose(AXB, (0, 0, 1.65)) and abs(AREA - 1.65) < 1e-12
assert abs(AXB @ A) < 1e-12 and abs(AXB @ B) < 1e-12

ALT = ("Axes x and y in perspective, in a horizontal plane. Two arrows a and b from the origin in that plane, with "
       "the angle theta between them, and the shaded parallelogram that they span, marked a b sin theta. From the "
       "origin an arrow a cross b points straight up, at a right angle to the plane, and a dashed arrow b cross a "
       "of the same length points straight down.")


@figure("f3-01-cross-parallelogram", size=(4.2, 2.9), view=(30, 24), alt=ALT)
def para(c):
    o = np.zeros(3)
    c.polygon3([o, A, A + B, B], fill="accent", k=0.8, opacity=0.8, edge="muted")
    c.arrow3(o, (2.2, 0, 0), color="muted", width=style.AXIS, label="x", pos="left")
    c.arrow3(o, (0, 1.9, 0), color="muted", width=style.AXIS, label="y", pos="right")
    c.arrow3(o, A, label="\\mathbf{a}", pos="below left")
    c.arrow3(o, B, label="\\mathbf{b}", pos="below right")
    c.angle(o, A, B, r=16)
    ta, tb = math.atan2(A[1], A[0]), math.atan2(B[1], B[0])
    t = ta + 0.75 * (tb - ta)                     # the label of theta, beside the line of b x a behind the plane
    c.label((0.42 * math.cos(t), 0.42 * math.sin(t), 0), "\\theta", pos="center")
    c.label(0.3 * A + 0.8 * B, "ab\\sin\\theta", pos="center")
    c.arrow3(o, AXB, color="accent", width=style.CURVE, label="\\mathbf{a}\\times\\mathbf{b}", pos="right")
    c.segment3(o, -AXB, color="ink", width=style.VECTOR, dash="dashed", arrow=True)
    c.label(-AXB, "\\mathbf{b}\\times\\mathbf{a}", pos="right")
