"""M3, Chapter 5, fig:orb-exr-circle. A circular orbit of radius a that passes through the centre of force O, for
@exr:orb-circle: the point at the angle phi from the diameter is at r = 2a cos(phi)."""

import math

import numpy as np

from phb.figlib import figure, style

PH = math.radians(35)
P = (2 * math.cos(PH) * math.cos(PH), 2 * math.cos(PH) * math.sin(PH))
ALT = ("A circle that passes through a dot O on its left edge. A dashed diameter runs from O through the centre. A line "
       "r goes from O to a point P on the circle, at the angle phi above the diameter.")


@figure("m3-05-exr-circle", size=(2.4, 1.8), alt=ALT)
def exr_circle(a):
    a.circle((1, 0), 1.0, color="ink", width=style.CURVE)
    a.segment((0, 0), (2, 0), color="muted", width=style.CONSTR, dash="dashed")
    a.point((1, 0), color="muted", r=1.3)
    a.segment((1, 0), (1 + math.cos(math.radians(-60)), math.sin(math.radians(-60))), color="muted",
              width=style.CONSTR)
    a.label((1 + 0.5 * math.cos(math.radians(-60)), 0.5 * math.sin(math.radians(-60))), "a", pos="right", gap=2)
    a.segment((0, 0), P, color="ink", width=style.VECTOR)
    a.label((P[0] / 2, P[1] / 2), "r", pos="above left", gap=2)
    a.point((0, 0), "O", pos="left", color="accent", r=2.6)
    a.point(P, "P", pos="above right", color="ink", r=2.0)
    a.angle((0, 0), (1, 0), P, label=r"\phi", r=16)
