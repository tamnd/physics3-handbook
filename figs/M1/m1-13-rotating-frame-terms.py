"""M1, Chapter 13, fig:rotating-frame-terms. The three extra terms on a body at r' that moves at v' in a frame that
turns anticlockwise (Omega out of the page) and speeds up (dOmega/dt also out of the page). The centrifugal force
points away from the axis, the Coriolis force at right angles to v' (to the right of it here), the Euler force along
the circle against the sense of the speeding up. The lengths are not to scale."""

import math

from phb.figlib import HALF, figure, style, tint

from _m1_13 import add, rot

ALT = ("A disc seen from above turns anticlockwise about its centre, where a dot in a circle shows Omega out of the "
       "page. A body sits on the disc up and to the right of the centre. Four arrows leave it: v prime, its "
       "velocity, down and to the left; the centrifugal force, straight away from the centre; the Coriolis force, "
       "at right angles to v prime, to its right; and the Euler force along the circle, clockwise.")

TH = math.radians(60)
R = 1.15


def unit(a):
    return (math.cos(a), math.sin(a))


@figure("m1-13-rotating-frame-terms", size=(HALF + 0.6, 2.8), alt=ALT)
def terms(c):
    c.circle((0, 0), 2.0, color="muted", width=style.VECTOR, fill=tint("muted", 0.92))
    c.arc((0, 0), 2.25, 200, 250, color="ink", width=style.CTRL, arrow="->")
    c.label(rot((2.25, 0), math.radians(225)), "\\boldsymbol{\\Omega}", pos="below left")
    c.circle((0, 0), 0.1, color="ink", width=style.CTRL, fill="white")
    c.point((0, 0), r=1.2)
    p = (R * math.cos(TH), R * math.sin(TH))
    c.arrow((0, 0), p, color="muted", width=style.CTRL, label="\\mathbf{r}'", pos="left", at=0.55)
    c.arrow(p, add(p, unit(TH + math.radians(135)), 0.9), color="ink", label="\\mathbf{v}'", pos="below")
    c.arrow(p, add(p, unit(TH), 0.8), color="accent", width=1.2, label="\\text{centrifugal}", pos="above right")
    c.arrow(p, add(p, unit(TH + math.radians(45)), 0.9), color="accent", width=1.2, label="\\text{Coriolis}",
            pos="above left")
    c.arrow(p, add(p, unit(TH - math.radians(90)), 0.7), color="accent", width=1.2, label="\\text{Euler}",
            pos="right")
    c.point(p, r=2.4)
