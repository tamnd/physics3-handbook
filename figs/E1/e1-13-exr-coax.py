"""E1, Chapter 13, fig:emw-exr-coax. A coaxial cable end on, for exr:emw-poynting-coax.

The inner wire (radius a) carries the current out of the page, the outer tube (radius b) carries it back into the
page. The point P lies between them at the distance r from the axis. The fields are for the reader to add.
"""

import math

from phb.figlib import WIDE, figure, style
from _e1_13 import into, outof

A, B, T = 0.35, 1.3, 0.1          # radius of the wire, inner radius of the tube, thickness of the tube

ALT = ("A coaxial cable seen end on: a small filled circle of radius a in the middle and a thick ring of radius b "
       "around it. A dot in a circle on the inner wire shows the current I out of the page; crosses in circles on the "
       "ring show the current into the page. A point P lies between the wire and the ring, at the distance r from "
       "the centre.")


@figure("e1-13-exr-coax", size=(WIDE * 0.75, 2.3), aspect="equal", alt=ALT)
def coax(c):
    c.view(-1.7, 1.9, -1.6, 1.6)
    c.circle((0, 0), B + T, color="ink", width=style.VECTOR)
    c.circle((0, 0), B, color="ink", width=style.VECTOR)
    c.circle((0, 0), A, color="ink", width=style.VECTOR, fill="light")
    outof(c, (0, 0), r=0.14, color="ink")
    for k in range(6):
        t = math.radians(30 + 60 * k)
        into(c, ((B + T / 2) * math.cos(t), (B + T / 2) * math.sin(t)), r=0.1, color="ink", width=style.CTRL)
    c.arrow((0, 0), (A * math.cos(math.radians(200)), A * math.sin(math.radians(200))), color="muted",
            width=style.CTRL, label="a", pos="left")
    c.arrow((0, 0), (B * math.cos(math.radians(250)), B * math.sin(math.radians(250))), color="muted",
            width=style.CTRL, label="b", pos="below left", at=0.7)
    p = (0.8 * math.cos(math.radians(20)), 0.8 * math.sin(math.radians(20)))
    c.segment((0, 0), p, color="muted", width=style.CTRL, dash="dashed")
    c.label((p[0] / 2, p[1] / 2), "r", pos="above")
    c.point(p, label="P", pos="right")
