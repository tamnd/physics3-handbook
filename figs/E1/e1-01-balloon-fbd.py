"""E1, Chapter 1, fig:chg-balloon-fbd. The free-body diagram of the right balloon, and the closed triangle of forces.

The trial of the text: m = 3.0 g, L = 1.00 m, d = 0.40 m, so theta = 11.5 degrees, mg = 0.0294 N,
F = mg tan(theta) = 0.0060 N and the tension F_T = mg / cos(theta) = 0.0300 N. The arrows are to scale (80 drawing units per
newton): F is a fifth of mg. (a) The forces at the centre of the balloon. (b) Tip to tail they close a right
triangle, with the angle theta between F_T and the vertical.
"""

import math

from _e1_01 import NEG

from phb.figlib import figure, style, tint

FORCE = "series3"   # forces in teal, apart from the blue of the negative balloon

m, g, L, d = 3.0e-3, 9.81, 1.00, 0.40
TH = math.asin(d / (2 * L))
MG = m * g
F = MG * math.tan(TH)
T = MG / math.cos(TH)
assert round(math.degrees(TH), 1) == 11.5 and round(math.tan(TH), 3) == 0.204 and round(F, 4) == 0.0060
assert abs(T * math.cos(TH) - MG) < 1e-15 and abs(T * math.sin(TH) - F) < 1e-15
S = 80.0

ALT = ("Left: the free-body diagram of the right balloon, with the tension F_T along the thread at angle theta to the "
       "vertical, the weight mg straight down, and the electric force F horizontal to the right. Right: the three "
       "forces drawn tip to tail form a closed right triangle, with mg vertical, F horizontal and F_T as the "
       "hypotenuse, and the angle theta between F_T and the vertical.")


@figure("e1-01-balloon-fbd", size=(3.6, 3.0), panels=2, ratios=(1.2, 1), alt=ALT)
def fbd(a, b):
    o = (0.0, 0.0)
    ut = (-math.sin(TH), math.cos(TH))
    # (a) the balloon and its forces
    r = 0.65
    a.circle(o, r, color=NEG, width=style.CTRL, fill=tint(NEG, 0.85))
    a.segment((ut[0] * r, ut[1] * r), (ut[0] * 3.3, ut[1] * 3.3), color="muted", width=style.CTRL)
    a.segment(o, (0, 3.0), color="muted", width=style.CONSTR, dash="dashed")
    tt = (ut[0] * T * S, ut[1] * T * S)
    a.arrow(o, tt, color=FORCE, width=style.CURVE)
    a.arrow(o, (0, -MG * S), color=FORCE, width=style.CURVE)
    a.arrow(o, (F * S, 0), color=FORCE, width=style.CURVE)
    a.angle(o, (0, 1), tt, label="\\theta", r=30)
    a.label(tt, "\\mathbf{F}_T", pos="left", color=FORCE)
    a.label((0, -MG * S), "m\\mathbf{g}", pos="right", color=FORCE)
    a.label((F * S, 0), "\\mathbf{F}", pos="right", color=FORCE)
    a.point(o, r=1.6)
    a.caption = "forces on the balloon"
    # (b) tip to tail: mg from A down to B, F from B to C, T from C back to A
    A = (0.0, 0.0)
    B = (0.0, -MG * S)
    C = (F * S, -MG * S)
    b.arrow(A, B, color=FORCE, width=style.CURVE)
    b.arrow(B, C, color=FORCE, width=style.CURVE)
    b.arrow(C, A, color=FORCE, width=style.CURVE)
    b.right_angle(B, A, C)
    b.angle(A, B, C, label="\\theta", r=34)
    b.label(((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), "m\\mathbf{g}", pos="left", color=FORCE)
    b.label(((B[0] + C[0]) / 2, B[1]), "\\mathbf{F}", pos="below", color=FORCE)
    b.label(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), "\\mathbf{F}_T", pos="right", color=FORCE)
    b.caption = "the sum is zero"
