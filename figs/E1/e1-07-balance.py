"""E1, Chapter 7, fig:mag-balance. A magnet on a scale weighs the force on a wire.

(a) Front view: a U-shaped magnet with N on the left and S on the right, so B = B x in the gap; the wire runs
through the gap at a right angle to the page with the current out of the page, I = I z. F = I l (z x x) = +I l B y:
up on the wire, and by the third law down on the magnet. (b) The change of the reading, dm = I l B / g, for
B = 0.20 T and l = 4.0 cm: 0.815 g per ampere; the point of ex:mag-balance is I = 1.5 A, dm = 1.22 g.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph
from _e1_07 import outof

G = 9.80665
K = 0.040 * 0.20 / G * 1000                # grams per ampere
assert round(1.5 * K, 2) == 1.22
assert np.cross([0, 0, 1.0], [1.0, 0, 0])[1] > 0

ALT = ("Two panels. The first shows a U-shaped magnet standing on a kitchen scale, with the north pole on the left "
       "and the south pole on the right of a gap. A wire held from above by a stand passes through the gap, with "
       "the current out of the page. An arrow on the wire points up, the force of the field; an arrow on the "
       "magnet points down, the force of the wire on the magnet. The second panel is a graph of the change of the "
       "reading in grams against the current in amperes: a straight line through zero that reaches 1.22 grams at "
       "1.5 amperes.")


@figure("e1-07-balance", size=(FULL * 0.9, 2.3), panels=2, share=False, alt=ALT)
def balance(a, b):
    # the scale
    a.polygon([(-1.6, -0.35), (1.6, -0.35), (1.6, 0.0), (-1.6, 0.0)], fill=tint("ink", 0.9), color="ink",
              width=style.VECTOR)
    a.polygon([(-0.5, -0.28), (0.5, -0.28), (0.5, -0.07), (-0.5, -0.07)], fill="white", color="ink",
              width=style.CTRL)
    a.text((0, -0.175), "scale", pos="center", size="footnotesize")
    # the magnet: a U with its poles facing across the gap
    u = [(-1.1, 0.0), (1.1, 0.0), (1.1, 1.4), (0.45, 1.4), (0.45, 0.4), (-0.45, 0.4), (-0.45, 1.4), (-1.1, 1.4)]
    a.polygon(u, fill=tint("ink", 0.82), color="ink", width=style.VECTOR)
    a.text((-0.78, 1.0), "N", pos="center")
    a.text((0.78, 1.0), "S", pos="center")
    for y in (0.62, 1.28):
        a.arrow((-0.42, y), (0.42, y), color="accent", width=style.CTRL)
    a.label((0.0, 0.6), r"\mathbf{B}", pos="below", color="accent", size="footnotesize")
    # the wire, out of the page, held from above
    a.path([(-0.06, 1.04), (-0.06, 2.0), (-1.4, 2.0)], color="muted", width=1.6)
    outof(a, (0.0, 0.95), r=0.09, color="ink")
    a.label((-0.1, 0.95), "I", pos="left")
    ph.force(a, (0.2, 1.0), (0, 0.6), r"I\boldsymbol{\ell}\times\mathbf{B}", pos="above")
    ph.force(a, (-1.35, 0.9), (0, -0.55), r"\mathbf{F}_\text{on magnet}", pos="left")
    a.caption = "the set-up"

    f = ph.Frame(b, (0, 2), (0, 1.8), box=(0, 0, 2.6, 2.0))
    f.axes("I", r"\Delta m", xunit="A", yunit="g", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1, 1.5])
    f.curve(lambda i: K * i, color="accent")
    f.point(1.5, 1.5 * K, color="ink", r=2.2)
    b.label(f(1.5, 1.5 * K), r"1.22\ \mathrm{g}", pos="left")
    b.caption = "the reading"
