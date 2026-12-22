"""S14, Chapter 8, fig:trd-book-pairs (ex:trd-book-pairs). A book at rest on a table, and the Earth (a ball under
the table, not to scale). The book is drawn a little above the table so that each arrow sits on its own body. Two
interactions: the Earth and the book (gravity, weight colour, one mark) and the table and the book (contact, colour
of the push of a surface, two marks). The book is at rest, so the two forces on it are equal (sec:inr-equilibrium);
each partner is equal to its force by the third law. So all four arrows have the same length. No values.
"""

import numpy as np

from _s14_08a import book, earth, pair_marks, table

from phb.figlib import figure
from phb.figlib import physics as ph

F = 0.42

ALT = ("A book lies above a table, drawn a little apart from it, and under the table a ball marked Earth stands for "
       "the Earth. "
       "From the middle of the book an arrow points down, marked pull of the Earth on the book. From the bottom of "
       "the book an arrow points up, marked push of the table on the book. From the top of the table an arrow points "
       "down, marked push of the book on the table. From the middle of the Earth an arrow points up, marked pull of "
       "the book on the Earth. All four arrows have the same length. The two pulls carry one small stroke each, and "
       "the two pushes carry two strokes each.")


@figure("s14-08-book-pairs", size=(5.3, 2.9), alt=ALT)
def book_pairs(c):
    top = 0.0
    table(c, -0.7, 0.7, top, leg=0.22)
    mid = book(c, -0.35, top + 0.55, w=0.7, h=0.14)
    ce = np.array([0.0, -1.25])
    earth(c, ce, r=0.35)

    x_w, x_n = -0.12, 0.12                   # the weight from the middle, the push of the table from the bottom
    w0 = np.array([x_w, mid[1]])
    ph.force(c, w0, (0.0, -F), kind="weight")
    pair_marks(c, w0, (0.0, -F))
    c.text(tuple(w0 - (0.0, F)), "pull of the Earth on the book", pos="left", gap=4, color="series1")
    n0 = np.array([x_n, top + 0.55])
    ph.force(c, n0, (0.0, F), kind="normal")
    pair_marks(c, n0, (0.0, F), n=2)
    c.text(tuple(n0 + (0.0, F)), "push of the table on the book", pos="right", gap=4, color="series3")
    t0 = np.array([x_n, top])
    ph.force(c, t0, (0.0, -F), kind="normal")
    pair_marks(c, t0, (0.0, -F), n=2)
    c.text(tuple(t0 - (0.0, F)), "push of the book on the table", pos="right", gap=4, color="series3")
    ph.force(c, ce, (0.0, F), kind="weight")
    pair_marks(c, ce, (0.0, F))
    c.text(tuple(ce + (0.0, F)), "pull of the book on the Earth", pos="left", gap=4, color="series1")
    c.text((0.38, ce[1] - 0.15), "Earth", pos="right", gap=2)
