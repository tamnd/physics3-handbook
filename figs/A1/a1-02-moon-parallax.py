"""A1, Chapter 2, fig:ems-moon-parallax. The horizontal parallax of the Moon: an observer who sees the Moon on the
horizon sees it at the angle pi_M from the direction seen from the centre of the Earth, and pi_M is the angle that
the radius of the Earth covers seen from the Moon.

The drawing puts the Moon 4.5 radii of the Earth away instead of 60, so the angle is 12.5 degrees instead of 57
minutes: it is not to scale. The program checks the number of the text: pi_M = arcsin(R_E/d_M) = 0.9507 degrees =
57.04 minutes at the mean distance, 384 400 km, with R_E = 6378.137 km.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

PI_M = math.degrees(math.asin(k.R_EQ / k.D_MOON))
assert round(PI_M, 4) == 0.9507 and round(PI_M * 60, 2) == 57.04 and round(PI_M * 60) == 57

DIST = 4.5                                    # the drawn distance of the Moon, in radii of the Earth
C = np.array([0.0, 0.0])
O = np.array([0.0, 1.0])                      # the observer
M = np.array([DIST, 1.0])                     # the Moon, on the horizon of the observer
u = (M - C) / np.linalg.norm(M - C)           # the direction to the Moon seen from the centre
P = O + 4.0 * u                               # the end of the line from O parallel to it
DRAWN = math.degrees(math.atan2(1.0, DIST))
assert abs(math.degrees(math.asin(1.0 / np.linalg.norm(M - C))) - DRAWN) < 1e-9   # the same angle at O and at M

ALT = ("A circle is the Earth, with its centre C and an observer O at the top. The horizon of O is a thick line "
       "across the top of the circle, and the Moon sits on it far to the right. A line from O along the horizon goes "
       "to the Moon; a line from the centre C goes to the Moon too. At the Moon the two lines meet at the angle "
       "pi_M, the angle that the radius of the Earth, from C to O, covers seen from the Moon. A dashed line from O "
       "parallel to the line from C to the Moon gives the direction seen from the centre; it makes the same angle "
       "pi_M with the horizon. At the mean distance pi_M is 57 minutes of arc. The drawing is not to scale.")


@figure("a1-02-moon-parallax", size=(WIDE, 2.3), alt=ALT)
def moon_parallax(c):
    c.circle(C, 1.0, color="ink", width=style.VECTOR, fill="white")
    k.horizon(c, -0.75, 0.75, 1.0)
    c.segment(C, O, color="ink", width=style.CTRL)
    c.label((0, 0.5), "R_E", pos="left", gap=3)
    c.right_angle(O, C, M, s=6)
    c.segment(C, M, color="ink", width=style.VECTOR)
    c.segment(O, P, color="muted", width=style.CTRL, dash="dashed")
    c.arrow(O + (0.75, 0), M - (0.3, 0), color="accent", width=style.CURVE)
    c.segment(O, O + (0.75, 0), color="accent", width=style.CURVE)
    k.moon_face(c, M, 0.22, 0.0)
    # the angle at the Moon and the same angle at the observer
    c.angle(M, M + (-1, 0), C, r=48)
    c.label(M + 1.95 * np.array([-math.cos(math.radians(DRAWN / 2)), -math.sin(math.radians(DRAWN / 2))]),
            r"\pi_M", pos="center", halo=True)
    c.angle(O, M, P, r=48)
    c.label(O + 1.95 * np.array([math.cos(math.radians(DRAWN / 2)), math.sin(math.radians(DRAWN / 2))]),
            r"\pi_M", pos="center", halo=True)
    c.point(C, r=1.6)
    c.point(O, r=1.8)
    c.label(C, "C", pos="below", gap=3)
    c.label(O, "O", pos="above left", gap=2)
    c.text(M, "Moon", pos="below", gap=9)
    c.text(P, "seen from the centre", pos="right", gap=3, color="mutedtext")
    c.text(O + (-0.75, 0), "horizon", pos="left", gap=3)
    c.text((2.2, -0.75), r"$\pi_M = 57'$ at the mean distance", pos="right", gap=0)
    k.not_to_scale(c, (3.2, -1.15))
