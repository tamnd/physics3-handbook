"""F3, Chapter 6, fig:dvc-loop. The circulation round a small square loop, the picture behind eq:dvc-curl-z.

(a) A square loop with one corner at (x, y) and the sides Delta x and Delta y, traced counterclockwise, in a flow v
drawn as one arrow at the middle of each side; on each side the part of v along the side is drawn in the accent,
from the middle of the side. (b) The flow v_x = u0 + s y with u0 = 0.5 and s = 0.5 (units of the drawing) at the
bottom and top sides: on the top side the flow, 0.75, runs against the direction of the loop more than it runs with
it on the bottom side, 0.25, so the circulation of the two sides is negative (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

S = 1.0
U0, SH = 0.5, 0.5


def vx(y):
    return U0 + SH * y


assert vx(0.0) * S - vx(S) * S < 0

# (a): the flow at the middles of the four sides, and the unit steps of the loop there
V = {"bottom": np.array([0.55, 0.25]), "right": np.array([0.2, 0.5]), "top": np.array([0.35, -0.3]),
     "left": np.array([0.3, -0.45])}
MID = {"bottom": (0.5, 0.0), "right": (1.0, 0.5), "top": (0.5, 1.0), "left": (0.0, 0.5)}
STEP = {"bottom": (1, 0), "right": (0, 1), "top": (-1, 0), "left": (0, -1)}

ALT = ("Two drawings of a small square loop. (a) A square with one corner at x, y and the sides Delta x and Delta y, "
       "with arrows round it counterclockwise. At the middle of each side a black arrow of the flow v points in some "
       "direction, and a coloured arrow along the side shows its part along the side. (b) A flow to the right that "
       "is faster higher up: a short arrow to the right along the bottom side, which runs with the loop, and a "
       "longer arrow to the right along the top side, which runs against the loop.")


def square(c):
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=style.VECTOR, fill=tint("ink", 0.95))
    for p, q in (((0.08, 0), (0.26, 0)), ((S, 0.08), (S, 0.26)), ((0.92, S), (0.74, S)), ((0, 0.92), (0, 0.74))):
        c.arrow(p, q, color="ink", width=style.VECTOR)


@figure("f3-06-loop", size=(FULL, 2.0), panels=2, alt=ALT)
def loop(a, b):
    a.view(-0.75, 1.75, -0.6, 1.6)
    square(a)
    for k in V:
        m, v, t = np.array(MID[k]), V[k], np.array(STEP[k], float)
        a.arrow(m, m + v, color="ink", width=style.VECTOR)
        a.arrow(m, m + (v @ t) * t, color="accent", width=style.CURVE)
    a.label(MID["right"] + V["right"], "\\mathbf{v}", pos="above right")
    a.point((0, 0), r=1.4)
    a.label((0, 0), "(x, y)", pos="below left")
    a.label((S / 2, 0), "\\Delta x", pos="below", gap=6)
    a.label((0, S / 2), "\\Delta y", pos="left", gap=6)
    a.caption = "the loop in a flow"

    b.view(-0.75, 1.75, -0.6, 1.6)
    square(b)
    k = 1.0
    b.arrow((0.5 - k * vx(0) / 2, -0.18), (0.5 + k * vx(0) / 2, -0.18), color="accent", width=style.CURVE)
    b.arrow((0.5 - k * vx(S) / 2, S + 0.18), (0.5 + k * vx(S) / 2, S + 0.18), color="accent", width=style.CURVE)
    b.label((0.5 + k * vx(0) / 2, -0.18), "v_x(y)", pos="right")
    b.label((0.5 + k * vx(S) / 2, S + 0.18), "v_x(y + \\Delta y)", pos="right")
    b.text((0.5, 0.78), "against", pos="center", size="small", color="mutedtext")
    b.text((0.5, 0.22), "with", pos="center", size="small", color="mutedtext")
    b.caption = "$v_x$ grows with $y$"
