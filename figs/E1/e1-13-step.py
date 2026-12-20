"""E1, Chapter 13, fig:emw-step. A front of uniform fields that moves along +z at the speed v (der:emw-step-speed).

Behind the front (z < z_f) E = E x-hat and B = B y-hat; ahead of it both are zero. (a) The plane of x and z, with z
to the right and x up: then y points out of the page, so B is drawn as dots. The loop C1 is gone round with the
clock (normal -y, into the page). (b) The plane of y and z, with z to the right and y up: then x points into the
page, so E is drawn as crosses. The loop C2 is gone round with the clock (normal +x, into the page). Each loop has
two sides of length l along the front, one behind it and one ahead.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_07 import crosses, dots

ZF = 2.0          # the front
LOOP = (1.2, 2.8, -0.6, 0.6)   # z0, z1, y0, y1 of each loop

ALT = ("Two panels. In each, a vertical dashed line is the front, with an arrow v that shows it moving to the right. "
       "In the first panel, with z to the right and x up, upward arrows of the electric field fill the region left of "
       "the front, together with dots for a magnetic field out of the page; right of the front there is no field. A "
       "rectangle C1 crosses the front, with arrows round it with the clock, and its vertical sides have the length "
       "l. In the second panel, with z to the right and y up, upward arrows of the magnetic field fill the region "
       "left of the front, together with crosses for an electric field into the page. A rectangle C2 crosses the "
       "front in the same way.")


def loop(c, name):
    z0, z1, y0, y1 = LOOP
    pts = [(z0, y0), (z0, y1), (z1, y1), (z1, y0)]
    c.polygon(pts, color="ink", width=style.CTRL)
    # arrows with the clock: up the left side, right along the top
    c.arrow((z0, -0.15), (z0, 0.15), color="ink", width=style.VECTOR)
    c.arrow(((z0 + z1) / 2 - 0.15, y1), ((z0 + z1) / 2 + 0.15, y1), color="ink", width=style.VECTOR)
    c.arrow((z1, 0.15), (z1, -0.15), color="ink", width=style.VECTOR)
    c.arrow(((z0 + z1) / 2 + 0.15, y0), ((z0 + z1) / 2 - 0.15, y0), color="ink", width=style.VECTOR)
    c.label((z1, y0), name, pos="below right")
    c.label((z1, 0.38), "\\ell", pos="right")


def front(c, up):
    c.view(-0.2, 4.3, -1.35, 1.45)
    c.segment((ZF, -1.15), (ZF, 1.15), color="muted", width=style.VECTOR, dash="dashed")
    c.arrow((ZF, 1.25), (ZF + 0.6, 1.25), color="ink", width=style.VECTOR)
    c.label((ZF + 0.3, 1.25), "v", pos="above")
    # the axes of the panel, below left
    c.arrow((3.3, -1.1), (3.85, -1.1), color="ink", width=style.AXIS)
    c.label((3.85, -1.1), "z", pos="right")
    c.arrow((3.3, -1.1), (3.3, -0.55), color="ink", width=style.AXIS)
    c.label((3.3, -0.55), up, pos="above")


@figure("e1-13-step", size=(FULL, 2.1), panels=2, alt=ALT)
def step(a, b):
    front(a, "x")
    for z in np.arange(0.2, ZF - 0.05, 0.5):
        a.arrow((z, -0.9), (z, -0.55), color="ink", width=style.VECTOR)
        a.arrow((z, 0.75), (z, 1.1), color="ink", width=style.VECTOR)
    a.label((0.2, 1.1), "\\mathbf{E}", pos="right")
    dots(a, 0.45, ZF - 0.2, -0.85, 0.85, step=0.55, color="accent", r=1.2)
    a.label((0.45, -0.25), "\\mathbf{B}", pos="left", color="accent")
    loop(a, "C_1")
    front(b, "y")
    for z in np.arange(0.2, ZF - 0.05, 0.5):
        b.arrow((z, -0.9), (z, -0.55), color="accent", width=style.VECTOR)
        b.arrow((z, 0.75), (z, 1.1), color="accent", width=style.VECTOR)
    b.label((0.2, 1.1), "\\mathbf{B}", pos="right", color="accent")
    crosses(b, 0.45, ZF - 0.2, -0.85, 0.85, step=0.55, color="ink", size=0.06)
    b.label((0.45, -0.25), "\\mathbf{E}", pos="left")
    loop(b, "C_2")
