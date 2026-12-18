"""M1, Chapter 11, fig:field-arrows-earth. The gravitational field of the Earth. (a) Arrows on a grid outside the
Earth, each pointing to the centre with a length in proportion to GM/r^2 (cut at the length of the arrow at r = 1.6R).
(b) A box 10 km wide at the ground: the field is almost uniform; at its sides the arrows lean in by 0.05 degrees."""

import math

from _m1_11 import R_MEAN, earth

from phb.figlib import WIDE, figure, style

LEAN = math.degrees(5e3 / R_MEAN)        # the lean of the arrows at 5 km from the middle of the box
assert abs(LEAN - 0.045) < 0.001

ALT = ("(a) The Earth as a disc, with field arrows on a grid of points outside it. Each arrow points to the centre "
       "of the Earth; the arrows near the Earth are long and those far away are short, as the inverse square of the "
       "distance. (b) A box 10 kilometres wide at the ground, with arrows of the same length that all point down: "
       "near the ground the field is almost uniform.")

L0 = 0.42      # the length of an arrow at r = 1.6 R, with R = 1


@figure("m1-11-field-arrows-earth", size=(WIDE, 2.4), panels=2, ratios=(1.5, 1), alt=ALT)
def arrows(a, b):
    earth(a, (0, 0), 1.0)
    a.label((0, 0), "M", pos="center")
    n = 9
    for i in range(n):
        for j in range(n):
            x, y = -2.4 + 4.8 * i / (n - 1), -2.4 + 4.8 * j / (n - 1)
            r = math.hypot(x, y)
            if r < 1.35:
                continue
            L = min(L0 * (1.6 / r) ** 2, L0)
            a.arrow((x, y), (x - L * x / r, y - L * y / r), color="accent", width=style.VECTOR)
    b.segment((-1.2, 0), (1.2, 0), color="ink", width=style.VECTOR)
    for i in range(7):
        xx = -1.2 + 0.4 * i
        b.segment((xx + 0.2, 0), (xx + 0.05, -0.15), color="muted", width=style.CONSTR)
    for i in range(5):
        for j in range(3):
            b.arrow((-1.0 + 0.5 * i, 0.6 + 0.65 * j), (-1.0 + 0.5 * i, 0.15 + 0.65 * j), color="accent",
                    width=style.VECTOR)
    b.label((1.25, 1.2), r"\mathbf{g}", pos="right", color="accent")
    b.text((0, -0.2), "ground, 10 km", pos="below", size="small")
