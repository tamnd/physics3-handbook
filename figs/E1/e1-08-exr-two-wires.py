"""E1, Chapter 8, fig:bsv-exr-two-wires. Two long wires 10 cm apart seen end on, the current out of the page in the
left one and into the page in the right one, the midpoint M and the point P at the third corner of the equal-sided
triangle on the two wires."""

import math

from _e1_08 import wire_in, wire_out

from phb.figlib import WIDE, figure, style

H = math.sqrt(3) / 2
ALT = ("Two wires seen end on, 10 cm apart: the left one with a dot for a current out of the page, the right one with "
       "a cross for a current into the page. The point M lies halfway between them, and the point P lies above M, "
       "at the top of an equal-sided triangle whose other corners are the wires.")


@figure("e1-08-exr-two-wires", size=(WIDE * 0.65, 1.8), alt=ALT)
def twowires(c):
    c.path([(-0.5, 0), (0.5, 0), (0, H)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    c.helper((0, 0), (0, H))
    wire_out(c, (-0.5, 0.0), r=0.09)
    wire_in(c, (0.5, 0.0), r=0.09)
    c.label((-0.5, 0.0), r"10\ \mathrm{A}", pos="left", gap=13)
    c.label((0.5, 0.0), r"10\ \mathrm{A}", pos="right", gap=13)
    c.point((0, 0), "M", pos="below")
    c.point((0, H), "P", pos="above")
    c.label((-0.25, H / 2), r"10\ \mathrm{cm}", pos="above left", gap=2)
