"""S15, Chapter 11, fig:moi-exr-three-masses (exr:moi-three-masses). A light rod 0.80 m long, drawn to scale
(S drawing units for each metre), with three small bodies: 0.30 kg at the end A, 0.60 kg at B, 0.40 m from A, and
0.20 kg at the other end C (TM_* of _s15_11c.py). The two axes, through A and through B, are at right angles to the page and are drawn end on.
Dimension lines mark AB and BC. The figure gives no moment of inertia: the problem asks for it.
"""

from _s15_10a import axis_mark
from _s15_11c import TM_M, TM_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert TM_M == (0.30, 0.60, 0.20) and TM_X == (0.0, 0.40, 0.80)

S = 1.75                              # drawing units for each metre of the rod
RB = (0.065, 0.085, 0.055)            # the radius of each body in the drawing, larger for more mass
XS = tuple(S * x for x in TM_X)       # the places of A, B and C in the drawing
NAMES = ("A", "B", "C")
Y_DIM = -0.24
MASS = tuple(rf"{m:.2f}\ \mathrm{{kg}}" for m in TM_M)
assert MASS == (r"0.30\ \mathrm{kg}", r"0.60\ \mathrm{kg}", r"0.20\ \mathrm{kg}")

ALT = ("A straight light rod drawn from left to right with three round bodies on it. At the left end, A, a body "
       "is labelled 0.30 kg. At B, in the middle, a larger body is labelled 0.60 kg. At the right end, C, a smaller "
       "body is labelled 0.20 kg. Dimension lines under the rod mark 0.40 m from A to B and 0.40 m from B to C. "
       "A small circle with a dot on A and another on B mark the two axes, at right angles to the page.")


@figure("s15-11-exr-three-masses", size=(3.7, 1.5), alt=ALT)
def picture(c):
    for i in range(2):                # the rod in two pieces, from body to body, so that it never covers a body
        c.segment((XS[i] + RB[i], 0.0), (XS[i + 1] - RB[i + 1], 0.0), color="ink", width=style.CURVE)
    for x, r, m, n in zip(XS, RB, MASS, NAMES):
        ph.ball(c, (x, 0.0), r, fill="muted", k=0.4)
        c.label((x, r), m, pos="above", gap=2.0)
        c.helper((x, -r), (x, Y_DIM - 0.03))
        c.label((x, Y_DIM), n, pos="below", gap=3.0)
    for x in XS[:2]:
        axis_mark(c, (x, 0.0), 0.022)
    ph.dimension(c, (XS[0], Y_DIM), (XS[1], Y_DIM), rf"{TM_X[1] - TM_X[0]:.2f}\ \mathrm{{m}}", offset=0.0)
    ph.dimension(c, (XS[1], Y_DIM), (XS[2], Y_DIM), rf"{TM_X[2] - TM_X[1]:.2f}\ \mathrm{{m}}", offset=0.0)
