"""F4, Chapter 9, fig:lgd-cos-sphere. The potential of the shell with V0 cos(theta) on it, ex:lgd-cos-sphere.

V0 = 10 V and the radius a; in the plane through the axis, x across and z up, in units of a. Inside, V = V0 z/a;
outside, V = V0 a^2 z/r^3; the two agree on r = a. The equipotentials V = +-2, +-4, +-6, +-8 V by marching squares
(physics.contour, 241 x 241 points on the box -2.4 a to 2.4 a): inside they are the chords z = V a/V0, outside the
closed loops of a dipole, the widest (2 V) reaching z = 2.236 a on the axis (asserted, 5^(1/2)). The shell is the
circle r = a, its upper half (sigma > 0) in accent and its lower half in ink. The chords 8 and -8 are labelled. The
widest loop reaches x = 1.387 a (asserted, at cos(theta) = 3^(-1/2)), so the labels sigma > 0 and sigma < 0 stand at
x = 1.5 a, z = +-1.35 a, clear of every loop, with thin leaders to the shell at 0.6 rad above and below the equator.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

V0, BOX = 10.0, 2.4
LEVELS = (-8, -6, -4, -2, 2, 4, 6, 8)


def pot(x, z):
    r2 = x * x + z * z
    return V0 * z if r2 <= 1 else V0 * z / r2 ** 1.5


assert abs(math.sqrt(V0 / 2) - 2.236) < 1e-3 and abs(pot(0, math.sqrt(5)) - 2) < 1e-12
XW = max(math.sqrt(5 * c) * math.sqrt(1 - c * c) for c in np.linspace(0.01, 1, 2000))
assert abs(XW - 1.387) < 1e-3 and XW < 1.45
LINES = {v: ph.contour(pot, (-BOX, BOX, -BOX, BOX), v, 240) for v in LEVELS}

ALT = ("A circle, the shell, in a plane through its axis, with its upper half highlighted and its lower half dark. "
       "Inside it are eight evenly spaced horizontal lines, the equipotentials from -8 volts near the bottom to 8 "
       "volts near the top, with no line through the centre. Each line meets the circle and goes on outside as a "
       "closed loop that bends back to the axis above the shell, or below it for the negative ones, like the field "
       "pattern of a small magnet; the loops of the smaller potentials reach farther out.")


@figure("f4-09-cos-sphere", size=(WIDE, 2.6), alt=ALT)
def cos_sphere(c):
    for v in LEVELS:
        for p in LINES[v]:
            c.path(p, color="ink", width=style.CTRL)
    c.path([(0, -BOX), (0, BOX + 0.15)], color="muted", width=style.CONSTR, arrow="->")
    c.label((0, BOX + 0.15), "z", pos="right", gap=2)
    c.arc((0, 0), 1.0, 0, 180, color="accent", width=style.CURVE)
    c.arc((0, 0), 1.0, 180, 360, color="ink", width=style.CURVE)
    for v in (8, -8):
        c.label((0.0, v / V0), f"{v}\\,\\mathrm{{V}}", pos="center", size="small", halo=True)
    for sg, txt, col in ((1, "\\sigma > 0", "accent"), (-1, "\\sigma < 0", "ink")):
        c.path([(math.cos(0.6), sg * math.sin(0.6)), (1.5, sg * 1.35)], color="muted", width=style.CONSTR)
        c.label((1.5, sg * 1.35), txt, pos="right", size="small", gap=1.5, color=col)
