"""S14, Chapter 8, fig:trd-interactions (sec:trd-interactions; the still of the moving figure trd-pairs). Three
interactions, each with its two forces: (a) a hand pushes a box (contact); (b) a bar magnet pulls an iron nail
(at a distance); (c) the Earth pulls an apple (at a distance; the Earth not to scale). In (b) each arrow starts at the end of
the body that faces the other body. In (a) the hand and the box
are drawn a little apart so that each arrow sits on its own body. In each panel the two arrows have the same length
and the same mark. No values.
"""

import numpy as np

from _s14_08a import apple, bar_magnet, earth, nail, pair_marks

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 0.34                     # the length of each arrow

ALT = ("Three panels. (a) A hand at the end of an arm, which comes down from the upper left, pushes on the left side of a box that stands on the ground. "
       "The hand and the box are drawn a little apart. An arrow from the side of the box points to the right, marked "
       "hand on box, and an arrow of the same length from the hand points to the left, marked box on hand. (b) A bar "
       "magnet with N and S on it lies to the left of an iron nail, with a gap between them. An arrow from the head "
       "of the nail points to the left, marked magnet on nail, and an arrow of the same length from the S end of the "
       "magnet points to the right, marked nail on magnet. (c) An apple above a ball that stands for the Earth. An "
       "arrow from the apple points down, marked Earth on apple, and an arrow of the same length from the middle of "
       "the Earth points up, marked apple on Earth. In each panel the two arrows carry the same number of small "
       "strokes.")


@figure("s14-08-interactions", size=(5.1, 1.9), panels=3, ratios=(1.0, 1.15, 0.85), alt=ALT)
def interactions(a, b, c):
    # (a) a hand pushes a box
    ph.ground(a, -0.15, 1.2, 0.0)
    ph.block(a, (0.78, 0.19), 0.36, 0.38)
    yh, xh = 0.23, 0.56                           # the hand, a little left of the box (its side at 0.60)
    a.path([(xh - 0.24, yh + 0.42), (xh - 0.05, yh + 0.03)], color="ink", width=3.2)
    a.rounded_rect(xh - 0.09, yh - 0.05, xh, yh + 0.07, 0.03, color="ink", width=style.CTRL, fill="white")
    on_box, on_hand = np.array([0.6, yh]), np.array([xh, yh])
    ph.force(a, on_box, (F + 0.08, 0.0))
    ph.force(a, on_hand, (-F - 0.08, 0.0))
    pair_marks(a, on_box, (F + 0.08, 0.0))
    pair_marks(a, on_hand, (-F - 0.08, 0.0))
    a.text((on_box[0] + F + 0.08, 0.38), "hand on box", pos="above", gap=2)
    a.text(tuple(on_hand - (F + 0.08, 0.0)), "box on hand", pos="below", gap=3)

    # (b) a magnet pulls a nail; each arrow starts at the end of the body that faces the other body
    end = bar_magnet(b, 0.0, 0.4, w=0.6, h=0.16)
    x_nail = end[0] + 0.78
    nail(b, x_nail, end[1], L=0.4)
    on_nail, on_mag = np.array([x_nail, end[1]]), end
    ph.force(b, on_nail, (-F, 0.0))
    ph.force(b, on_mag, (F, 0.0))
    pair_marks(b, on_nail, (-F, 0.0), n=2)
    pair_marks(b, on_mag, (F, 0.0), n=2)
    b.text(tuple(on_nail - (F / 2, 0.0)), "magnet on nail", pos="below", gap=6)
    b.text(tuple(on_mag + (F / 2, 0.0)), "nail on magnet", pos="above", gap=6)

    # (c) the Earth pulls an apple
    ce = np.array([0.0, -0.1])
    earth(c, ce, r=0.3)
    pa = np.array([0.0, 1.05])
    apple(c, pa, r=0.09)
    ph.force(c, pa, (0.0, -F))
    ph.force(c, ce, (0.0, F))
    pair_marks(c, pa, (0.0, -F), n=3)
    pair_marks(c, ce, (0.0, F), n=3)
    c.text(tuple(pa - (0.0, F / 2)), "Earth on apple", pos="right", gap=5)
    c.text(tuple(ce + (0.0, F)), "apple on Earth", pos="right", gap=4)
