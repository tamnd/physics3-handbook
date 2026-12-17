"""M1, Chapter 5, fig:prob-bullet-block. A bullet hits a block on a table, stays in it, and the block slides to
a stop."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import ground

ALT = ("A bullet moves to the right toward a wooden block at rest on a rough table. The bullet stays in the "
       "block, and the block slides a distance d before it stops; the stopped block is drawn dashed.")


@figure("m1-05-prob-bullet-block", size=(WIDE, 1.3), alt=ALT)
def bullet(c):
    ground(c, -0.6, 8.6, 0.0)
    c.polygon([(-0.3, 0.5), (0.2, 0.5), (0.35, 0.56), (0.2, 0.62), (-0.3, 0.62)], color="series2",
              fill=tint("series2", 0.4))
    c.arrow((0.5, 0.56), (1.6, 0.56), color="series2", width=1.2, label="v", pos="above")
    c.polygon([(2.2, 0.0), (3.4, 0.0), (3.4, 1.0), (2.2, 1.0)], color="series1", fill=tint("series1", 0.7))
    c.path([(6.2, 0.0), (7.4, 0.0), (7.4, 1.0), (6.2, 1.0)], color="series1", dash="dashed", closed=True)
    c.brace((2.2, 1.15), (6.2, 1.15), "d")
    c.label((2.8, 0.5), "M", pos="center")
