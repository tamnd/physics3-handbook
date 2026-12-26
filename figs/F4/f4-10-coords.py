"""F4, Chapter 10, fig:bsl-coords. Polar coordinates on a drum head, with the small piece of area r dr dphi.

The rim r = a is the unit circle, drawn thick, with its name at the upper left. The line phi = 0 runs from the centre
O to the right, thin. P is at r = 0.55, phi = 32 degrees, on the radius drawn from O; the angle phi is an arc of
radius 0.2. The piece between r = 0.55 and 0.75 and phi = 32 and 46 degrees is filled with a tint of accent; its
radial side is labelled Delta r (at its outer end, to the right, clear of P) and its inner arc, of length r Delta phi
with r = OP, is labelled r Delta phi (above left, inside the rim).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

R0, R1 = 0.55, 0.75
A0, A1 = math.radians(32), math.radians(46)

ALT = ("A circle of radius a, the rim of a drum head, drawn thick. From its centre O a thin line runs to the right "
       "as the line phi = 0, and a radius runs up to the point P at the distance r and the angle phi. Next to P a "
       "small highlighted piece is cut out between two circles and two radii; its sides are marked delta r along "
       "the radius and r delta phi along the arc.")


def pt(r, a):
    return (r * math.cos(a), r * math.sin(a))


@figure("f4-10-coords", size=(WIDE, 2.2), alt=ALT)
def coords(c):
    t1 = np.linspace(A0, A1, 30)
    piece = [pt(R1, a) for a in t1] + [pt(R0, a) for a in t1[::-1]]
    c.path(piece, color="accent", width=style.CTRL, closed=True, fill=tint("accent", 0.5))
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    c.path([(0, 0), (1.25, 0)], color="muted", width=style.CONSTR)
    c.label((1.25, 0), "\\varphi = 0", pos="right", size="small", gap=2)
    c.path([(0, 0), pt(R0, A0)], color="ink", width=style.VECTOR)
    c.label(pt(R0 * 0.6, A0), "r", pos="above left", gap=1.5)
    c.arc((0, 0), 0.2, 0, 32, color="ink", width=style.CTRL)
    c.label(pt(0.2, A0 / 2), "\\varphi", pos="right", size="small", gap=2)
    c.point((0, 0), color="ink", r=1.5)
    c.label((0, 0), "\\mathrm{O}", pos="left", gap=2.5)
    c.point(pt(R0, A0), color="ink", r=1.7)
    c.label(pt(R0, A0), "\\mathrm{P}", pos="below right", gap=2)
    c.label(pt(R1, A0), "\\Delta r", pos="right", size="small", gap=3)
    c.label(pt(R0, (A0 + A1) / 2), "r\\,\\Delta\\varphi", pos="above left", size="small", gap=2)
    c.label(pt(1.0, math.radians(135)), "r = a", pos="above left", gap=2)
