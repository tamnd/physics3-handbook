"""F7, Chapter 2, fig:exr-nas-equant, exr:nas-equant-angle. An equant with e = 0.1: a circle of radius 1 about the
centre C at the origin, the Earth at (-0.1, 0), the equant Q at (0.1, 0). The line from Q has turned 90 degrees
and meets the circle at P = (0.1, sqrt(1 - 0.01))."""

import math

from phb.figlib import figure

E = 0.1
P = (E, math.sqrt(1 - E * E))
assert round(P[1], 4) == 0.995

ALT = ("A circle of radius 1 with its centre C at the origin of x and y axes. A point marked Earth at minus 0.1 and a "
       "point marked Q at plus 0.1 on the x axis. A vertical line rises from Q to a point P on the circle, and the "
       "right angle at Q is marked 90 degrees. Thin lines join P to C and to the Earth.")


@figure("f7-02-exr-equant", size=(2.6, 2.6), alt=ALT)
def exr_equant(c):
    c.view(-1.3, 1.35, -1.25, 1.35)
    c.arrow((-1.25, 0), (1.3, 0), color="ink", width=0.5, label="x", pos="below")
    c.arrow((0, -1.2), (0, 1.3), color="ink", width=0.5, label="y", pos="left")
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.segment((E, 0), P, color="accent", width=1.1)
    c.segment((0, 0), P, color="muted", width=0.5)
    c.segment((-E, 0), P, color="muted", width=0.5)
    c.right_angle((E, 0), (1, 0), P)
    c.text((E, 0), "90°", pos=45, gap=9)
    c.point((0, 0), r=1.8)
    c.label((0, 0), "C", pos="below", gap=2, halo=True)
    c.point((-E, 0), r=1.8)
    c.text((-E, 0), "Earth", pos="above left", gap=3)
    c.point((E, 0), color="accent", r=1.8)
    c.label((E, 0), "Q", pos="below right", gap=2)
    c.point(P, color="accent", r=1.8)
    c.label(P, "P", pos="above right", gap=2)
