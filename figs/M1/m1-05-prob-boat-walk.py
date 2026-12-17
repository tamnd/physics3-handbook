"""M1, Chapter 5, fig:prob-boat-walk. A person walks from one end of a boat to the other on still water."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import person

ALT = ("A boat 4 m long floats on still water. A person stands at its left end and walks to its right end, drawn "
       "dashed. The question is how far the boat moves.")


@figure("m1-05-prob-boat-walk", size=(WIDE, 1.7), alt=ALT)
def boat(c):
    c.path([(-0.8, 0.35), (6.6, 0.35)], color="series1", width=0.8)
    for i in range(8):
        x = -0.6 + 0.95 * i
        c.path([(x, 0.15), (x + 0.2, 0.22), (x + 0.4, 0.15)], color="series1", width=0.4)
    c.polygon([(0.0, 0.85), (5.6, 0.85), (5.1, 0.1), (0.4, 0.1)], color="series2", fill=tint("series2", 0.75))
    person(c, 0.6, 0.85, h=1.6)
    person(c, 5.0, 0.85, h=1.6, color="muted")
    c.arrow((1.4, 2.25), (4.2, 2.25), color="ink", width=0.9)
    c.text((2.8, 2.3), "walks", pos="above", size="footnotesize")
    c.brace((5.6, -0.05), (0.0, -0.05), "4\\,\\mathrm{m}")
