"""E1, Chapter 2, fig:efl-exr-triangle (exr:efl-triangle). Three charges on the corners of an equilateral triangle of
side 10 cm: +2.0 nC at A (top) and B (lower left), -2.0 nC at C (lower right). O is the centre."""

import math

from _e1_02 import charge

from phb.figlib import HALF, figure

ALT = ("An equilateral triangle with sides of 10 cm. A positive charge sits at the top corner A and at the lower left "
       "corner B, and a negative charge at the lower right corner C. A point O marks the centre of the triangle.")

A, B, C = (0.0, 10 * math.sqrt(3) / 2), (-5.0, 0.0), (5.0, 0.0)
O = (0.0, 10 * math.sqrt(3) / 6)


@figure("e1-02-exr-triangle", size=(HALF, 2.3), alt=ALT)
def tri(c):
    c.view(-8.5, 8.5, -3.2, 11.2)
    c.polygon([A, B, C], color="muted", width=0.5)
    for p, q, lab, pos in ((A, 1, r"A\ (+2.0\ \mathrm{nC})", "right"), (B, 1, r"B\ (+2.0\ \mathrm{nC})", "below"),
                          (C, -1, r"C\ (-2.0\ \mathrm{nC})", "below")):
        charge(c, p, q, r=0.7)
        c.label(p, lab, pos=pos, gap=11, halo=True)
    c.point(O, label="O", pos="right")
    c.label((-2.5, 4.33), r"10\ \mathrm{cm}", pos="above left", gap=4)
