"""A1, Chapter 2, fig:ems-eratosthenes. The measurement of Eratosthenes, not to scale: a cut through the Earth along
the meridian of Syene and Alexandria, with parallel rays of the Sun coming down from above. At Syene the ray runs
along the vertical and the pointer casts no shadow; at Alexandria the ray that grazes the top of the pointer makes
the angle Delta theta with it, and the verticals of the two cities meet at the same angle at the centre of the
Earth (alternate angles, der:ems-circumference). The arc between the cities is s.

The numbers are those of Cleomedes in the text: Delta theta = 360/50 = 7.2 degrees and s = 5000 stadia, so
C = 250000 stadia (@eq:ems-circumference). The drawing opens the angle to 24 degrees and makes the pointers 0.4 of
the radius of the Earth, so that the angles can be seen.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure

DTHETA = 360 / 50                 # the angle of the shadow at Alexandria, degrees
S_STADIA = 5000
assert DTHETA == 7.2 and round(360 / DTHETA * S_STADIA) == 250000

DRAW = 24.0                       # the angle as drawn, degrees (not to scale)
G = 0.4                           # the length of a pointer, in radii of the Earth (not to scale)
O = np.zeros(2)


def unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


US, UA = unit(90.0), unit(90.0 + DRAW)      # the verticals of Syene (straight up) and of Alexandria (to the north)
S, A = US, UA
TS, TA = S + G * US, A + G * UA              # the tops of the two pointers
DOWN = np.array([0.0, -1.0])                 # the direction of the rays of the Sun
TANG = unit(180.0 + DRAW)                    # the ground at Alexandria, toward the north
# the tip of the shadow at Alexandria: the ray through the top of the pointer meets the ground
s_tip = (TA[0] - A[0]) / TANG[0]
TIP = A + s_tip * TANG
assert abs(TIP[0] - TA[0]) < 1e-12 and s_tip > 0
assert abs(s_tip - G * math.tan(math.radians(DRAW))) < 1e-12


def ang(u, v):
    return math.degrees(math.acos(float(np.clip(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v), -1, 1))))


# alternate angles: the ray and the pointer at Alexandria make the same angle as the two verticals at the centre
assert abs(ang(DOWN, A - TA) - ang(US, UA)) < 1e-9

ALT = ("A cut through the Earth, a large circle, with its centre marked. Parallel vertical rays of the Sun come "
       "down from above. At the top of the circle stands the pointer of Syene; one ray runs straight down along it, "
       "so it casts no shadow. To the left, further north, stands the pointer of Alexandria, tilted with the curve "
       "of the Earth. The ray that grazes its top reaches the ground beyond its foot, so it casts a short shadow, "
       "and the ray makes the angle delta theta with the pointer. Dashed lines from the centre of the Earth through "
       "the two cities meet at the same angle delta theta. The arc of the surface between the cities is s. The "
       "values are delta theta = 7.2 degrees and s = 5000 stadia. The drawing is not to scale.")


@figure("a1-02-eratosthenes", size=(WIDE, 3.0), alt=ALT)
def eratosthenes(c):
    c.circle(O, 1.0, color="ink", width=0.8, fill="white")
    # the arc between the cities
    c.arc(O, 1.0, 90.0, 90.0 + DRAW, color="ink", width=2.0)
    c.label(0.88 * unit(90.0 + DRAW / 2), "s", pos="center")
    # the verticals of the two cities, from the centre
    c.segment(O, S, color="ink", width=0.5, dash="dashed")
    c.segment(O, A, color="ink", width=0.5, dash="dashed")
    c.angle(O, S, A, r=40)
    c.label(0.6 * unit(90.0 + DRAW / 2), r"\Delta\theta", pos="center")
    c.point(O, r=1.6)
    c.text(O, "centre of the Earth", pos="below", gap=3)
    # the rays of the Sun: one down the pointer of Syene, one over the top of the pointer of Alexandria
    top = 1.75
    for x in (-0.19, 0.95):
        y = math.sqrt(1 - x * x)
        c.arrow((x, top), (x, y), color="accent", width=0.8)
    c.arrow((0.0, top), (0.0, TS[1] + 0.02), color="accent", width=0.8)
    c.segment(TS, S, color="accent", width=0.8)
    c.arrow((TA[0], top), (TA[0], TA[1] + 0.02), color="accent", width=0.8)
    c.segment(TA, TIP, color="accent", width=0.8)
    c.text((0.97, top - 0.08), "parallel rays of the Sun", pos="right", gap=2, color="accent")
    # the ground and the pointers
    for P, U, T, south, north in ((S, US, TS, 0.3, 0.12), (A, UA, TA, 0.08, 0.2)):
        t = np.array([-U[1], U[0]])
        c.path([P - south * t, P + north * t], color="ink", width=1.2)
        c.segment(P, T, color="ink", width=1.6)
    c.segment(A, TIP, color="muted", width=3.0)
    c.text(A + 0.2 * TANG, "shadow", pos="left", gap=3, color="mutedtext")
    c.text(TS, "Syene", pos="above right", gap=2)
    c.text(S + (0.12, 0.0), "no shadow", pos="above right", gap=2, color="mutedtext")
    c.text(TA, "Alexandria", pos="left", gap=3)
    # the angle between the ray and the pointer at Alexandria
    c.angle(TA, TA + DOWN, A, r=24)
    c.label(TA + (0.0, -0.25), r"\Delta\theta", pos="left", gap=3)
    c.text((0.0, -0.5), f"$\\Delta\\theta = {DTHETA:.1f}^\\circ$", pos="center")
    c.text((0.0, -0.68), f"$s = {S_STADIA}$ stadia", pos="center")
    k.not_to_scale(c, (0.0, -0.86))
