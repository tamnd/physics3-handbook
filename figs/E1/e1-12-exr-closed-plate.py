"""E1, Chapter 12, fig:mxw-exr-closed-plate. A closed surface S (dashed) round the left plate of a charging
capacitor, seen from the side. The wire with the current I enters S, and S passes through the gap, where the field
lines of E cross it."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A side view of a capacitor while a current I charges it. A dashed closed surface S holds the left plate: the "
       "wire with the current I enters it from the left, and its right side passes through the gap, where the field "
       "lines of E cross it to the right plate.")


@figure("e1-12-exr-closed-plate", size=(WIDE * 0.75, 1.9), alt=ALT)
def exr_closed_plate(c):
    c.view(-0.2, 4.2, -1.3, 1.3)
    ph.wire(c, [(0, 0), (2.0, 0)])
    ph.wire(c, [(2.8, 0), (4.1, 0)])
    c.segment((2.0, -0.9), (2.0, 0.9), color="accent", width=2.2)
    c.segment((2.8, -0.9), (2.8, 0.9), color="ink", width=2.2)
    c.label((2.0, 0.9), "+", pos="above left", color="accent")
    c.label((2.8, 0.9), "-", pos="above right")
    for y in (-0.75, -0.35, 0.05, 0.45):
        c.arrow((2.04, y), (2.76, y), color="ink", width=style.CTRL)
    c.label((2.4, 0.5), r"\mathbf{E}", pos="above")
    c.rounded_rect(1.0, -1.15, 2.4, 1.15, 0.25, color="mutedtext", width=style.VECTOR, dash="dashed")
    c.label((1.0, 0.8), "S", pos="left", color="mutedtext")
    ph.current(c, (0, 0), (0.9, 0), label="I", side=1, length=0.45)
