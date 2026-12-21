"""A1, Chapter 1, fig:sky-top. The Earth as a top, not to scale.

The side view has the plane of the orbit across the page and its normal up the page, with the Sun to the left. The
axis of the Earth, the angular momentum L of the spin, leans by the obliquity 23.44 degrees from the normal, toward
the Sun, so the near side of the equatorial bulge lies below the plane of the orbit and the far side above it. The pull
of the Sun on the near side is the larger, and with r x F (x right, y up, z out of the page) the torque on the bulge is
into the page. The tip of L moves into the page, so L turns on the cone of half angle 23.44 degrees about the normal,
clockwise seen from the north, the opposite way to the spin. The program checks the sign of the torque. The bulge is
drawn far larger than the true flattening, 1/298.
"""

import math

import numpy as np

import _a1_01 as k

from phb.figlib import WIDE, figure, style

EPS = 23.44
R = 1.0                     # the radius of the Earth in the drawing
BULGE = 1.2                 # the half width of the bulge in the drawing
U = np.array([-math.sin(math.radians(EPS)), math.cos(math.radians(EPS))])   # the axis, leaning toward the Sun
E = np.array([math.cos(math.radians(EPS)), math.sin(math.radians(EPS))])    # the equator, across the axis
SUN = np.array([-3.4, 0.0])
LL = 2.35                   # the length of L
TIP = LL * U
H = TIP[1]                  # the height of the circle of the cone
A = abs(TIP[0])             # its radius
B = 0.22                    # its half height on the page (seen from a little above)


def torque_z(r, f) -> float:
    return r[0] * f[1] - r[1] * f[0]


# the near bulge (toward the Sun) is below the plane, the far one above; the pulls fall as the inverse square of the
# distance to the Sun in the drawing, so the near pull is the larger (its arrow is NEAR_LEN long)
NEAR, FAR = -BULGE * E, BULGE * E
assert NEAR[1] < 0 < FAR[1]
NEAR_LEN = 0.95


def pull(p) -> np.ndarray:
    """The pull of the Sun on a piece of the bulge at p, in the units of the arrow on the near side."""
    d = SUN - p
    return NEAR_LEN * np.linalg.norm(SUN - NEAR) ** 2 / np.linalg.norm(d) ** 2 * d / np.linalg.norm(d)


TAU = torque_z(NEAR, pull(NEAR)) + torque_z(FAR, pull(FAR))
assert TAU < 0                        # into the page

ALT = ("A side view of the Earth as a top, not to scale, with the Sun to the left and the plane of the orbit across "
       "the page. The axis of the Earth, the arrow L of the angular momentum of the spin, leans by 23.44 degrees from "
       "the normal to the orbit, toward the Sun. The shaded bulge at the equator is pulled toward the Sun, harder on "
       "the near side, which lies below the plane, than on the far side. This gives a torque tau into the page, "
       "marked by a circle with a cross at the tip of L. L turns on a cone of half angle 23.44 degrees about the "
       "normal, the opposite way to the spin, which is marked by a curved arrow about the axis.")


@figure("a1-01-top", size=(WIDE, 3.1), alt=ALT)
def top(c):
    c.view(-3.9, 1.9, -1.5, 3.25)
    # the plane of the orbit and its normal
    c.path([(-3.0, 0), (2.0, 0)], color="muted", width=style.CONSTR)
    c.text((2.0, 0), "orbit", pos="below left", gap=2, color="muted")
    c.path([(0, -1.35), (0, H + 0.55)], color="muted", width=style.CONSTR, dash="dashed")
    c.text((0, H + 0.55), "normal to the orbit", pos="above", gap=1, color="muted")
    # the Earth and its bulge, the band where the oblate outline is outside the sphere
    t = np.linspace(0, 2 * math.pi, 145)
    oblate = [BULGE * math.cos(s) * E + R * math.sin(s) * U for s in t]
    c.region(oblate, color="muted", k=0.6)
    c.circle((0, 0), R, color="ink", width=style.VECTOR, fill="white")
    c.path(oblate, color="ink", width=style.VECTOR, closed=True)
    c.path([-BULGE * E, BULGE * E], color="ink", width=style.CONSTR, dash="dashed")
    c.text(FAR + (0.02, 0.05), "bulge", pos="above right", gap=2)
    # the pulls of the Sun on the two sides of the bulge
    k.sun(c, SUN, r=0.22, ray=0.1)
    c.text(SUN, "Sun", pos="below", gap=13)
    for p in (NEAR, FAR):
        c.arrow(p, p + pull(p), color="ink", width=1.0)
    # the cone of L about the normal
    for s in (-1, 1):
        c.path([(0, 0), (s * A, H)], color="muted", width=style.CONSTR)
    ring = [(A * math.cos(s), H + B * math.sin(s)) for s in np.linspace(math.pi, 2 * math.pi, 60)]
    c.path(ring, color="muted", width=style.CTRL)
    back = [(A * math.cos(s), H + B * math.sin(s)) for s in np.linspace(0, math.pi, 60)]
    c.path(back, color="muted", width=style.CONSTR, dash="dotted")
    turn = [(A * math.cos(s), H + B * math.sin(s)) for s in np.linspace(math.radians(158), math.radians(112), 20)]
    c.path(turn, color="accent", width=1.0, arrow="->")
    # L, the spin, the angle and the torque at the tip of L
    c.arrow((0, 0), TIP - 0.1 * U, color="accent", width=1.4)
    c.label(0.62 * TIP, r"\mathbf{L}", pos="left", gap=4, color="accent")
    sp = [1.3 * U + 0.42 * math.cos(s) * E + 0.11 * math.sin(s) * U for s in np.linspace(3.4, 6.0, 40)]
    c.path(sp, color="ink", width=style.CTRL, arrow="->")
    c.angle((0, 0), (0, 1), TIP, r=92)
    c.label(2.02 * np.array([math.cos(math.radians(90 + EPS / 2)), math.sin(math.radians(90 + EPS / 2))]),
            r"23.44^\circ", pos="center", gap=0, halo=True)
    c.circle(TIP, 0.11, color="ink", width=style.VECTOR, fill="white")
    d = 0.11 / math.sqrt(2)
    c.path([TIP + (-d, -d), TIP + (d, d)], color="ink", width=style.CTRL)
    c.path([TIP + (-d, d), TIP + (d, -d)], color="ink", width=style.CTRL)
    c.label(TIP, r"\boldsymbol{\tau}", pos="above left", gap=5)
    k.not_to_scale(c, (-3.8, 3.1), pos="right")
