"""E1, Chapter 2, fig:efl-lines-square. Four charges on the corners of a square, computed: (a) four equal positive
charges, with a zero of the field at the centre; (b) charges of alternating sign (a quadrupole), with the lines going
from each positive charge to its two negative neighbours."""

from _e1_02 import charge, draw_lines, lines

from phb.figlib import WIDE, figure

ALT = ("Two panels with four charges on the corners of a square. In the first, all four charges are positive; their "
       "lines go outward and bend away from the centre, where the field is zero. In the second, the signs alternate "
       "round the square; the lines go from each positive charge to the two negative charges next to it.")
BOX = (-2.3, 2.3, -2.3, 2.3)
SQ = [(-0.8, -0.8), (0.8, -0.8), (0.8, 0.8), (-0.8, 0.8)]


@figure("e1-02-lines-square", size=(WIDE, 2.1), panels=2, alt=ALT)
def square(a, b):
    for c, signs in ((a, (1, 1, 1, 1)), (b, (1, -1, 1, -1))):
        charges = [(float(s), p) for s, p in zip(signs, SQ)]
        paths = lines(charges, per_unit=12, box=(-8, 8, -8, 8), r0=0.12, h=0.015, offset=0.25, nmax=8000)
        c.view(*BOX)
        draw_lines(c, paths, heads=(0.5,), clip=BOX)
        for s, p in charges:
            charge(c, p, s, r=0.14)
        if signs[1] == 1:
            c.point((0.0, 0.0), color="ink", hollow=True, r=2.2)
