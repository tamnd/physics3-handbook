"""M3, Chapter 1, fig:cns-hoop-coordinates. The bead on the hoop in two descriptions: the Cartesian x and y from the
centre, tied by x^2 + y^2 = R^2, and the angle theta from the lowest point, counterclockwise, @eq:cns-hoop-xy. The bead
is drawn at theta = 55 degrees."""

import math

import _m3_01 as k
from phb.figlib import FULL, figure, style

TH = math.radians(55)

ALT = ("A circle of radius R about the origin of x and y axes. A bead sits on the circle to the lower right. Dashed "
       "lines from the bead meet the axes at x and y. A radius from the centre to the bead makes the angle theta "
       "with the downward vertical, which is drawn dashed.")


@figure("m3-01-hoop-coordinates", size=(0.6 * FULL, 2.5), alt=ALT)
def coords(c):
    c.view(-1.45, 1.6, -1.35, 1.35)
    c.arrow((-1.3, 0), (1.4, 0), color="ink", width=style.AXIS)
    c.arrow((0, -1.25), (0, 1.25), color="ink", width=style.AXIS)
    c.label((1.4, 0), "x", pos="right", gap=2)
    c.label((0, 1.25), "y", pos="right", gap=3)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    p = k.on_hoop(TH)
    c.segment((0, 0), (0, -1.0), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), p, color="ink", width=style.VECTOR)
    c.label(p / 2, "R", pos="above right", gap=2)
    c.angle((0, 0), (0, -1), p, r"\theta", r=18)
    c.segment(p, (p[0], 0), color="muted", width=style.CTRL, dash="dashed")
    c.segment(p, (0, p[1]), color="muted", width=style.CTRL, dash="dashed")
    c.label((p[0], 0), "x", pos="above", gap=2)
    c.label((0, p[1]), "y", pos="left", gap=2)
    k.bead(c, p)
