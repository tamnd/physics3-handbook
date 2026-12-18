"""E1, Chapter 2, fig:efl-lines-like. The field lines of two equal positive charges, computed: 16 lines leave
each charge; no line ends on a charge; the field is zero midway, and the lines toward the other charge turn away
from that point."""

from _e1_02 import charge, draw_lines, lines

from phb.figlib import WIDE, figure

ALT = ("The field lines of two equal positive charges side by side. Each charge sends out lines in all directions. "
       "The lines between the charges bend away from each other, and no line goes from one charge to the other. A "
       "point midway between the charges marks where the field is zero.")
BOX = (-3.4, 3.4, -2.2, 2.2)


@figure("e1-02-lines-like", size=(WIDE, 2.75), alt=ALT)
def like(c):
    paths = lines([(1.0, (-1.0, 0.0)), (1.0, (1.0, 0.0))], per_unit=16, box=(-6, 6, -6, 6), r0=0.13, h=0.02,
                  offset=0.0)
    assert len(paths) == 32
    c.view(*BOX)
    draw_lines(c, paths, heads=(0.3,), clip=BOX)
    charge(c, (-1.0, 0.0), 1, r=0.16, label="+q", pos="above left")
    charge(c, (1.0, 0.0), 1, r=0.16, label="+q", pos="above right")
    c.point((0.0, 0.0), color="ink", hollow=True, r=2.2)
