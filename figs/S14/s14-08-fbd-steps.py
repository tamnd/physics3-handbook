"""S14, Chapter 8, fig:trd-fbd-steps (sec:trd-fbd), the still of the moving figure trd-fbd-builder. A hand pushes a
book along a table, and the book speeds up. (a) The scene, with a dashed line around the one body, the book. (b) The
free-body diagram: the book as a dot, with its four forces from the dot and its acceleration beside it. No values:
the weight and the push of the table have the same length (the book does not move up or down), and the push of the
hand is longer than the friction of the table (the book speeds up to the right).
"""

import numpy as np

from _s14_03a import acc_arrow
from _s14_08a import book, table

from phb.figlib import figure, style
from phb.figlib import physics as ph

W, P, FR = 0.42, 0.40, 0.22
assert P > FR

ALT = ("Two panels. (a) A book lies on a table, and a fist at the end of an arm pushes on its left end. A dashed "
       "oval goes around the book, under the words the body: the book. (b) A dot. From the dot an arrow points up, "
       "marked push of the table, and an arrow of the same length points down, marked weight. An arrow points to "
       "the right, marked push of the hand, and a shorter arrow points to the left, marked friction of the table. "
       "Below and to the left of the dot a thin arrow to the right is marked a.")


@figure("s14-08-fbd-steps", size=(5.3, 1.9), panels=2, ratios=(1.0, 1.35), alt=ALT)
def fbd_steps(a, b):
    table(a, -0.75, 0.75, 0.0, leg=0.42)
    mid = book(a, -0.2, 0.0, w=0.55, h=0.14)
    fx = -0.21
    a.path([(fx - 0.06, 0.08), (-0.8, 0.45)], color="ink", width=3.0)
    a.rounded_rect(fx - 0.1, 0.02, fx, 0.12, 0.025, color="ink", width=style.CTRL, fill="white")
    ph.ellipse(a, mid, 0.4, 0.17, color="ink", width=style.CTRL, dash="dashed")
    a.text((mid[0], mid[1] + 0.17), "the body: the book", pos="above", gap=3)

    m = np.array([0.0, 0.0])
    ph.force(b, m, (0.0, W), kind="normal")
    ph.force(b, m, (0.0, -W), kind="weight")
    ph.force(b, m, (P, 0.0), kind="push")
    ph.force(b, m, (-FR, 0.0), kind="friction")
    b.point(m, r=1.8)
    b.text((0.0, W), "push of the table", pos="right", gap=4, color="series3")
    b.text((0.0, -W), "weight", pos="right", gap=4, color="series1")
    b.text((P, 0.0), "push of the hand", pos="right", gap=3)
    b.text((-FR, 0.0), "friction of the table", pos="left", gap=3, color="series2")
    acc_arrow(b, (-0.75, -0.3), (-0.35, -0.3))
    b.label((-0.55, -0.3), r"\mathbf{a}", pos="above", gap=3)
