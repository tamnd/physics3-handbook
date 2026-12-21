"""A1, Chapter 1, fig:sky-orbit-seasons. The Earth on its orbit at the equinoxes and the solstices, seen from above the
north side of the orbit, at a slant, and not to scale.

The frame: x toward the vernal equinox, z the north pole of the ecliptic. The Earth is at the heliocentric longitude
lambda + 180 degrees when the Sun is at lambda: at (-1, 0, 0) at the March equinox, (0, -1, 0) at the June solstice,
(1, 0, 0) at the September equinox and (0, 1, 0) at the December solstice. The axis is fixed in space, toward the
north celestial pole, (0, sin eps, cos eps) with eps = 23.44 degrees: it leans toward the Sun in June and away from
it in December. The night half of each Earth, the half away from the Sun, is grey.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure, style, tint

EPS = math.radians(23.44)
AXIS = np.array([0.0, math.sin(EPS), math.cos(EPS)])
R, r = 2.3, 0.3
# (name, heliocentric longitude of the Earth in degrees, place of the label, its offset from the centre)
SEASONS = [("March equinox", 180, "above left", (-0.15, 0.3)), ("June solstice", 270, "left", (-0.3, 0.0)),
           ("September equinox", 0, "below", (0.0, -0.3)), ("December solstice", 90, "right", (0.3, 0.0))]


def earth_at(lon):
    a = math.radians(lon)
    return R * np.array([math.cos(a), math.sin(a), 0.0])


# June: the axis leans toward the Sun; December: away; the equinoxes: at right angles to the line to the Sun
assert np.dot(AXIS, -earth_at(270)) > 0 and np.dot(AXIS, -earth_at(90)) < 0
assert abs(np.dot(AXIS, earth_at(0))) < 1e-12 and abs(np.dot(AXIS, earth_at(180))) < 1e-12


EL = math.radians(24)
VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])    # toward the eye: azimuth 0, elevation 24 degrees


def night_edge(e, s, n=60):
    """The edge of the part of the night half of the Earth at e that faces the eye, the Sun in the direction s.

    It runs along the visible half of the terminator, the great circle at right angles to s, and back along the
    limb, the circle at right angles to the line of sight, on the night side.
    """
    a = VIEW - np.dot(VIEW, s) * s
    a /= np.linalg.norm(a)                     # the point of the terminator nearest the eye
    b = np.cross(s, a)                         # on the terminator and on the limb
    w = np.cross(VIEW, b)
    w *= 1 if np.dot(w, s) < 0 else -1         # the point of the limb on the night side
    term = [math.cos(t) * a + math.sin(t) * b for t in np.linspace(math.pi / 2, -math.pi / 2, n)]
    limb = [math.cos(t) * -b + math.sin(t) * w for t in np.linspace(0, math.pi, n)]
    return [e + r * d for d in term + limb]


ALT = ("The orbit of the Earth, an ellipse seen at a slant from above its north side, with the Sun at the centre, "
       "not to scale. The Earth is drawn at four places, each with its axis leaning the same way, to the right, "
       "and with the part of its night half that faces us grey: at the March equinox at the back, almost all lit, "
       "the June solstice on the left, half dark on its left side, the September equinox at the front, almost all "
       "dark, and the December solstice on the right, half dark on its right side. An arrow on the "
       "orbit shows the motion, counterclockwise seen from the north. On the left, in June, the north end of the "
       "axis leans toward the Sun; on the right, in December, it leans away. At the two equinoxes the axis is at "
       "right angles to the line to the Sun.")


@figure("a1-01-orbit-seasons", size=(FULL, 2.9), view=(0, 24), alt=ALT)
def orbit_seasons(c):
    t = np.linspace(0, 2 * math.pi, 241)
    c.path([(R * math.cos(a), R * math.sin(a), 0.0) for a in t], color="ink", width=style.VECTOR, closed=True)
    arc = [(R * math.cos(a), R * math.sin(a), 0.0) for a in np.radians(np.linspace(25, 55, 20))]
    c.path(arc, color="ink", width=style.VECTOR, arrow="->")
    arc = [(R * math.cos(a), R * math.sin(a), 0.0) for a in np.radians(np.linspace(205, 235, 20))]
    c.path(arc, color="ink", width=style.VECTOR, arrow="->")
    k.sun(c, c.P((0.0, 0.0, 0.0)), r=0.2, ray=0.12)
    for name, lon, pos, off in SEASONS:
        e = earth_at(lon)
        s = -e / np.linalg.norm(e)                       # toward the Sun
        p = c.P(e)
        c.circle(p, r, color="ink", width=style.VECTOR, fill="white")
        c.path(c.P(np.array(night_edge(e, s))), color=None, closed=True, fill=tint("muted", 0.45))
        c.circle(p, r, color="ink", width=style.VECTOR)
        top = e + 1.75 * r * AXIS
        c.path([e - 1.75 * r * AXIS, top], color="ink", width=style.VECTOR)
        c.text(top, "N", pos="above", gap=1.5)
        c.text(p + off, name, pos=pos, gap=3)
    k.not_to_scale(c, (R + 0.35, -1.25), pos="right")
