"""E1, Chapter 2, fig:efl-exr-read-map (exr:efl-read-map). A computed field-line map of two charges A = +3 at
(-1, 0) and B = +1 at (1, 0), 6 lines for each unit of charge (18 and 6). The charges are drawn without their signs;
the reader finds the signs from the arrows and the ratio from the counts. The field is zero on the axis at
x = (sqrt 3 - 1)/(sqrt 3 + 1) = 0.268, nearer to B."""

import math

from _e1_02 import draw_lines, field, lines

from phb.figlib import WIDE, figure

CHARGES = [(3.0, (-1.0, 0.0)), (1.0, (1.0, 0.0))]
X0 = (math.sqrt(3) - 1) / (math.sqrt(3) + 1)
assert abs(field(CHARGES, (X0, 0.0))[0]) < 1e-12
ALT = ("A field-line map of two charges, A on the left and B on the right, drawn as plain grey discs without signs. "
       "Eighteen lines leave A and six lines leave B, all with arrows pointing away from the charges. Between the "
       "charges, nearer to B, the lines turn away from each other.")
BOX = (-3.6, 3.6, -2.4, 2.4)


@figure("e1-02-exr-read-map", size=(WIDE, 2.8), alt=ALT)
def readmap(c):
    paths = lines(CHARGES, per_unit=6, box=(-9, 9, -9, 9), r0=0.15, h=0.015, offset=0.0)
    assert len(paths) == 24
    c.view(*BOX)
    draw_lines(c, paths, heads=(0.25,), clip=BOX)
    for name, (_, p) in zip("AB", CHARGES):
        c.circle(p, 0.16, color="ink", fill="light", width=0.8, layer=3)
        c.label(p, name, pos="above left", gap=7, halo=True)
