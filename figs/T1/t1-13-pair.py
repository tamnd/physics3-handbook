"""T1, Chapter 13, fig:rgs-pair. The room that two hard balls take from each other.

Two balls of radius r that touch. The centre of the second cannot come into the dashed sphere of radius 2r about the
centre of the first, whose volume is 2^3 = 8 times that of a ball.
"""

from _t1_13 import arc

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two equal balls of radius r touch each other. A dashed circle of radius 2 r has its centre at the centre of "
       "the first ball and passes through the centre of the second. The ring between the first ball and the dashed "
       "circle is shaded.")


@figure("t1-13-pair", size=(WIDE, 2.2), alt=ALT)
def pair(c):
    r = 0.5
    c.polygon(arc(0, 0, 2 * r, 0, 360, 72), fill=tint("series2", 0.88), color=None)
    c.path(arc(0, 0, 2 * r, 0, 360, 72), color="series2", width=style.VECTOR, dash="dashed")
    c.polygon(arc(0, 0, r, 0, 360, 60), fill=tint("series1", 0.6), color="ink", width=style.VECTOR)
    c.polygon(arc(2 * r, 0, r, 0, 360, 60), fill=tint("series1", 0.8), color="ink", width=style.VECTOR)
    c.point((0, 0), r=1.6)
    c.point((2 * r, 0), r=1.6)
    ph.dimension(c, (0, 0), (0, r), "r", offset=0.0)
    ph.dimension(c, (0, 0), (2 * r, 0), None, offset=-0.18, ext=False)
    c.label((0.6 * r, -0.18), "2r", pos="below", gap=2)
    c.path([(-0.72, 0.42), (-1.15, 0.7)], color="muted", width=style.CONSTR)
    c.text((-1.15, 0.7), "closed to the centre", pos="left", gap=2)
