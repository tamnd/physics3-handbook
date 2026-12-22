"""A1, Chapter 2, fig:ems-exr-crescent (exr:ems-quarter-lit). Left: the Sun, the Earth and the Moon seen from the
north, with the elongation E at the Earth and the phase angle psi at the Moon, not to scale. Right: the disc of the
Moon as it looks from the Earth with a quarter of its area lit, k = 0.25.

The Moon is drawn where the solution puts it: cos psi = 2k - 1 = -0.5, psi = 120 degrees, E = 180 - psi = 60 degrees
east of the Sun, an evening crescent lit on the right (west). The figure gives no angle in numbers, since the exercise
asks for them. The lines to the far Sun are drawn parallel up to a break.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

K_LIT = 0.25
PSI = math.degrees(math.acos(2 * K_LIT - 1))
E = 180.0 - PSI
assert abs(PSI - 120) < 1e-9 and abs(k.lit_fraction(PSI) - K_LIT) < 1e-12

D = 1.5             # the Earth-Moon distance in the drawing
XB = 2.0            # the break in the lines to the Sun
SUN = np.array([2.85, 0.5 * D * math.sin(math.radians(E))])

ALT = ("Two panels. Left, a view from the north, not to scale: the Earth, the Moon above it and a little to the "
       "right, and the Sun far to the right, with the lines from the Earth and from the Moon to the Sun nearly "
       "parallel and broken to show that the Sun is far. The angle at the Earth between the Sun and the Moon is "
       "marked E, the elongation, and the angle at the Moon between the Sun and the Earth is marked psi, the phase "
       "angle. Right, the disc of the Moon as it looks from the Earth, a crescent lit on the right with a quarter of "
       "its area lit, k = 0.25.")


def broken(c, p):
    """The line from p to the Sun, horizontal up to the break, then a short piece into the Sun."""
    q = np.array([XB, p[1]])
    c.segment(p, q, color="ink", width=style.VECTOR)
    for dx in (0.0, 0.07):
        c.segment(q + (0.06 + dx - 0.04, -0.07), q + (0.06 + dx + 0.04, 0.07), color="ink", width=style.VECTOR)
    s = q + (0.2, 0.0)
    v = SUN - s
    c.segment(s, SUN - 0.2 * v / np.linalg.norm(v), color="ink", width=style.VECTOR)


@figure("a1-02-exr-crescent", size=(WIDE, 2.0), alt=ALT)
def exr_crescent(a):
    earth = np.array([0.0, 0.0])
    moon = D * np.array([math.cos(math.radians(E)), math.sin(math.radians(E))])
    a.segment(earth, moon, color="ink", width=style.VECTOR)
    broken(a, earth)
    broken(a, moon)
    k.moon_face(a, earth, 0.11, 90.0, waxing=True)
    k.moon_face(a, moon, 0.08, 90.0, waxing=True)
    k.sun(a, SUN, r=0.13, ray=0.08)
    a.angle(earth, (1.0, 0.0), moon, "E", r=16)
    a.angle(moon, earth, moon + (1.0, 0.0), r"\psi", r=14)
    a.text(earth, "Earth", pos="below", gap=6)
    a.text(moon, "Moon", pos="left", gap=6)
    a.text(SUN, "Sun", pos="below", gap=12, halo=True)
    k.not_to_scale(a, (-0.3, -0.42), pos="right")

    disc, r = np.array([4.05, 0.62]), 0.68
    k.moon_face(a, disc, r, PSI, waxing=True)
    a.label(disc - (0.0, r), "k = 0.25", pos="below", gap=5)
