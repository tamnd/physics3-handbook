"""S14, Chapter 6, fig:fst-eq-book. A book at rest on a table (sec:fst-equilibrium).

(a) The book on the table, seen from the side. (b) The book by itself, with the two forces on it drawn from its centre:
the push of the table up and the weight down, with the same length, because the book is in equilibrium. The colours
are the force colours of the physics kit (normal and weight).
"""

from _s14_04b import book
from _s14_05b import table

from phb.figlib import figure
from phb.figlib import physics as ph

TOP = 0.75            # the table top in panel (a)
BW, BH = 0.55, 0.12   # the book
L = 0.55              # the length of each force arrow in panel (b)

ALT = ("Two drawings. (a) A side view of a table with a closed book lying flat on its top. (b) The book by itself as a "
       "flat box. An arrow marked push of the table points up from the centre of the book, and an arrow marked "
       "weight points down from the centre. The two arrows have the same length.")


@figure("s14-06-eq-book", size=(4.2, 1.9), panels=2, share=True, alt=ALT)
def eq_book(a, b):
    ph.ground(a, -0.1, 1.6, y=0.0)
    table(a, 1.4, TOP, 0.1, leg=0.12)
    book(a, 0.5, TOP, w=BW, h=BH)
    a.text((0.5 + BW / 2, TOP + BH), "book", pos="above", gap=3)
    a.text((1.4, TOP - 0.03), "table", pos="right", gap=4)
    ph.block(b, (0.0, 0.0), w=BW, h=BH, fill="muted")
    top = ph.force(b, (0.0, 0.0), (0.0, L), kind="normal")
    bot = ph.force(b, (0.0, 0.0), (0.0, -L), kind="weight")
    b.text(top, "push of the table", pos="right", gap=4, color="series3")
    b.text(bot, "weight", pos="right", gap=4, color="series1")
