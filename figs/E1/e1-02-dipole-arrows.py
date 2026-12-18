"""E1, Chapter 2, fig:efl-dipole-arrows. The direction of the field of a dipole (p up) on a grid, as arrows of one
length, with six field lines drawn in grey. On the axis E is along p; on the bisector E is against p. The lines
leave +q at the angles alpha = 40, 55 and 80 degrees from p on each side; the line constant
cos(theta+) - cos(theta-) = cos(alpha) - 1 makes them cross the bisector at 2.1, 1.1 and 0.55 (d = 0.5), inside the
picture."""

import math

from _e1_02 import arrow_grid, charge, draw_lines, trace

from phb.figlib import WIDE, figure

CHARGES = [(1.0, (0.0, 0.25)), (-1.0, (0.0, -0.25))]
ALT = ("A dipole drawn upright at the centre of a grid of short arrows of equal length. The arrows show the "
       "direction of the field: up along the axis above and below the dipole, down along the horizontal line through "
       "its centre, and round in loops between. Six grey field lines go from the top charge round to the bottom one "
       "in loops on both sides.")


@figure("e1-02-dipole-arrows", size=(WIDE, 2.7), alt=ALT)
def arrows(c):
    c.view(-2.8, 2.8, -2.3, 2.3)
    xs = [x / 2 for x in range(-5, 6)]
    ys = [y / 2 for y in range(-4, 5)]
    arrow_grid(c, CHARGES, xs, ys, cap=0.3, skip=0.35, fixed=True, color="ink", width=0.6)
    paths = []
    for a in (40, 55, 80):
        for side in (1, -1):
            phi = math.radians(90 - side * a)
            st = (0.08 * math.cos(phi), 0.25 + 0.08 * math.sin(phi))
            pts, end = trace(CHARGES, st, 1.0, (-20, 20, -20, 20), 0.01, 20000, stop=0.08)
            assert end == 1, (a, end)
            paths.append(pts)
    draw_lines(c, paths, color="muted", width=0.5, heads=(), clip=(-2.8, 2.8, -2.3, 2.3))
    charge(c, CHARGES[0][1], 1, r=0.1)
    charge(c, CHARGES[1][1], -1, r=0.1)
