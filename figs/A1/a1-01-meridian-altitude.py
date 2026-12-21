"""A1, Chapter 1, fig:sky-meridian-altitude. The plane of the meridian at the latitude phi, seen from the east (south
on the left, as in fig:sky-frames). The celestial equator crosses the meridian 90 - phi above the south point S, a
star of declination delta crosses delta above it, at h = 90 - phi + delta (eq:sky-meridian-altitude), and the pole
P is phi above the north point N, at right angles to the equator.

The drawing takes phi = 35 and delta = 20 degrees. The program also checks the numbers of the text for Hanoi
(phi = 21.03): the equator at 68.97, Sirius (delta = -16.75) at 52.22 and Aldebaran (delta = 16.56) at 85.53.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import figure

PHI, DEC = 35.0, 20.0
H = 90.0 - PHI + DEC
assert abs(k.altaz(0.0, DEC, PHI)[0] - H) < 1e-9 and abs(k.altaz(0.0, 90.0, PHI)[0] - PHI) < 1e-9
LAT = k.PLACES["Hanoi"][0]
assert abs(k.altaz(0.0, 0.0, LAT)[0] - 68.97) < 0.005
assert abs(k.altaz(0.0, -16.75, LAT)[0] - 52.22) < 0.01 and abs(k.altaz(0.0, 16.56, LAT)[0] - 85.53) < 0.01


def south(alt):
    """The point of the meridian at the altitude alt above the south point: the south is on the left."""
    return np.array([-math.cos(math.radians(alt)), math.sin(math.radians(alt))])


def north(alt):
    return np.array([math.cos(math.radians(alt)), math.sin(math.radians(alt))])


Q, X, P = south(90 - PHI), south(H), north(PHI)
assert abs(Q @ P) < 1e-12                         # the equator is at right angles to the axis

ALT = ("A half circle is the meridian above the horizon, seen from the east, with the south point S on the left, "
       "the north point N on the right and the zenith Z at the top. A dashed line from the centre O goes to the "
       "celestial equator, at 90 degrees minus phi above S. A star X is delta above the equator, at the altitude "
       "h equal to 90 degrees minus phi plus delta. The pole P is at phi above N, at right angles to the equator.")


def mark(c, r, a0, a1, text, color="ink", width=0.5, at=None):
    c.arc((0, 0), r, a0, a1, color=color, width=width)
    t = math.radians(at if at is not None else (a0 + a1) / 2)
    c.label((r * math.cos(t), r * math.sin(t)), text, pos=math.degrees(t), gap=2, color=color, halo=True)


@figure("a1-01-meridian-altitude", size=(3.7, 2.3), alt=ALT)
def meridian_altitude(c):
    O = np.zeros(2)
    c.arc(O, 1.0, 0, 180, color="ink", width=0.8)
    k.horizon(c, -1.3, -0.2, 0.0, depth=0.1, gap=0.12)           # no hatches under O, where its label goes
    k.horizon(c, 0.2, 1.3, 0.0, depth=0.1, gap=0.12)
    c.path([(-0.2, 0.0), (0.2, 0.0)], color="ink", width=k.HORIZON)
    c.segment(O, (0, 1), color="muted", width=0.4, dash="dashed")
    k.equator(c, [O, Q])
    c.segment(O, P, color="ink", width=0.5)
    c.segment(O, X, color="accent", width=1.2)
    c.right_angle(O, Q, P)
    mark(c, 0.30, 180 - (90 - PHI), 180, r"90^\circ - \phi")
    mark(c, 0.55, 180 - H, 180 - (90 - PHI), r"\delta")
    mark(c, 0.80, 180 - H, 180, "h", color="accent", width=0.8, at=180 - H * 0.62)
    mark(c, 0.40, 0, PHI, r"\phi")
    for q, name, pos in ((Q, None, None), (P, "P", "above right"), (X, "X", "above left"), (O, "O", "below")):
        c.point(q, r=1.6 if name != "X" else 2.4)
        if name:
            c.label(q, name, pos=pos, gap=2.5, halo=name == "O")
    c.text((-1.0, 0), "S", pos="above left", gap=2)
    c.text((1.0, 0), "N", pos="above right", gap=2)
    c.text((0, 1.0), "Z", pos="above", gap=2)
    c.text(Q, "celestial equator", pos="left", gap=3)
