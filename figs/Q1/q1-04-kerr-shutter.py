"""Q1, Chapter 4, fig:pho-kerr-shutter. The idea of the fast shutter of Lawrence and Beams (1928), a scheme not to
scale and not their drawing: light from a spark passes a polarizer, a Kerr cell and a second polarizer crossed with
the first, and falls on the photocell; a voltage pulse on the plates of the cell opens the shutter."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A scheme in a row from left to right. A spark on the left, labelled spark, sends light, labelled light, "
       "along a horizontal line. The light passes a first polarizer, drawn as a thin plate with a vertical "
       "double arrow and labelled polarizer, then a box labelled Kerr cell with two metal plates inside, then a "
       "second plate with a horizontal double arrow, labelled crossed polarizer, and falls on a photocell on the "
       "right, labelled photocell. Below the Kerr cell a wire from its lower plate leads to a box labelled "
       "voltage pulse, with a sketch of a short rectangular pulse.")

Y = 0.0


@figure("q1-04-kerr-shutter", size=(FULL, 1.9), alt=ALT)
def kerr(c):
    for a in range(0, 360, 45):
        r = math.radians(a)
        c.segment((-3.6 + 0.12 * math.cos(r), Y + 0.12 * math.sin(r)),
                  (-3.6 + 0.3 * math.cos(r), Y + 0.3 * math.sin(r)), color="accent", width=style.CTRL)
    c.text((-3.6, Y - 0.35), "spark", pos="below")
    c.arrow((-3.25, Y), (3.0, Y), color="accent", width=style.VECTOR)
    c.text((-2.6, Y + 0.05), "light", pos="above", color="accent")
    for x, vertical, name in ((-1.9, True, "polarizer"), (1.5, False, "crossed polarizer")):
        c.polygon([(x - 0.05, -0.55), (x + 0.05, -0.55), (x + 0.05, 0.55), (x - 0.05, 0.55)], fill="light",
                  color="ink", width=style.CTRL)
        if vertical:
            c.arrow((x - 0.25, -0.35), (x - 0.25, 0.35), color="ink", width=style.CTRL, both=True)
        else:
            c.arrow((x - 0.45, 0.4), (x - 0.15, 0.4), color="ink", width=style.CTRL, both=True)
        c.text((x, 0.55), name, pos="above")
    c.rounded_rect(-0.9, -0.55, 0.7, 0.55, 0.1, color="ink", width=style.VECTOR)
    c.segment((-0.6, 0.3), (0.4, 0.3), color="ink", width=style.CURVE)
    c.segment((-0.6, -0.3), (0.4, -0.3), color="ink", width=style.CURVE)
    c.text((-0.1, 0.55), "Kerr cell", pos="above")
    ph.wire(c, [(-0.1, -0.3), (-0.1, -0.95)])
    c.rounded_rect(-0.75, -1.45, 0.55, -0.95, 0.08, color="ink", width=style.CTRL)
    c.path([(-0.55, -1.35), (-0.3, -1.35), (-0.3, -1.05), (0.0, -1.05), (0.0, -1.35), (0.35, -1.35)],
           color="ink", width=style.CTRL)
    c.text((0.6, -1.2), "voltage pulse", pos="right")
    c.circle((3.35, Y), 0.35, color="ink", width=style.VECTOR)
    c.arc((3.35, Y), 0.2, 110, 250, color="ink", width=style.CURVE)
    c.text((3.7, -0.4), "photocell", pos="below left")
