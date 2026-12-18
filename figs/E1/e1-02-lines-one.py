"""E1, Chapter 2, fig:efl-lines-one. The field lines of one point charge, computed: (a) +q, 12 lines out; (b) -q,
12 lines in. The lines are straight and spread evenly in angle."""

from _e1_02 import charge, draw_lines, lines

from phb.figlib import HALF, figure

ALT = ("Two panels. In the first, twelve straight lines go out from a positive charge in all directions, with "
       "arrows pointing outward. In the second, twelve straight lines come in to a negative charge, with arrows "
       "pointing inward.")
BOX = (-2.0, 2.0, -2.0, 2.0)


@figure("e1-02-lines-one", size=(2 * HALF * 0.9, 2.2), panels=2, alt=ALT)
def one(a, b):
    for c, q in ((a, 1.0), (b, -1.0)):
        paths = lines([(q, (0.0, 0.0))], per_unit=12, box=(-3, 3, -3, 3), r0=0.2, h=0.05)
        assert len(paths) == 12
        c.view(*BOX)
        draw_lines(c, paths, heads=(0.45,), clip=BOX)
        charge(c, (0.0, 0.0), q, r=0.2)
