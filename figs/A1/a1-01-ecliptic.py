"""A1, Chapter 1, fig:sky-ecliptic. The ecliptic on the celestial sphere, tilted by the obliquity epsilon = 23.44
degrees to the celestial equator. The two great circles cross at the equinoxes V (March) and A (September); the
Sun is furthest north of the equator at the June solstice and furthest south at the December solstice, and it moves
east along the ecliptic by about 1 degree a day.

The sphere is drawn in the equator frame (x toward V, z toward the north celestial pole P). The points of the
ecliptic come from the helper sun_radec (ecliptic longitude 0 to 360 degrees) with OBLIQUITY = 23.436 degrees.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

EPS = k.OBLIQUITY
assert abs(EPS - 23.44) < 0.005


def u(ra, dec):
    r, d = math.radians(ra), math.radians(dec)
    return np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])


def ecl(lam):
    return u(*k.sun_radec(lam))


assert abs(k.sun_radec(90.0)[1] - EPS) < 1e-9 and abs(k.sun_radec(270.0)[1] + EPS) < 1e-9
assert abs(k.sun_radec(0.0)[1]) < 1e-12 and abs(k.sun_radec(180.0)[1]) < 1e-12
assert abs(360 / 365.2422 - 1.0) < 0.02                 # about 1 degree a day

ALT = ("A sphere seen from outside, with the north celestial pole P at the top. The celestial equator is a dashed "
       "circle round the middle. The ecliptic is a second dashed great circle, tilted to the equator by epsilon, "
       "23.44 degrees. The two circles cross at the vernal equinox V, at the front, and at the autumnal equinox A, "
       "at the back. The June solstice is the point of the ecliptic furthest north of the equator and the December "
       "solstice the point furthest south. The Sun is drawn on the ecliptic past V, with an arrow showing its "
       "motion east, about 1 degree a day.")


def curve(c, pts, color, width, dash):
    """A circle of the sphere: the near part as asked, the far part thin and dotted, in the same colour."""
    k.front_back(c, pts, color=color, width=width, dash=dash, back_color=color if color == "accent" else "muted",
                 back_width=0.5 if color == "accent" else k.BACKW)


@figure("a1-01-ecliptic", size=(WIDE, 3.0), view=(20, 18), alt=ALT)
def ecliptic(c):
    o = np.zeros(3)
    P = np.array([0.0, 0.0, 1.0])
    k.outline(c)
    curve(c, k.circle3(o, P, 1.0, 361), "ink", k.CIRCLE, "dashed")
    ec = np.array([ecl(l) for l in np.linspace(0, 360, 361)])
    curve(c, ec, "accent", 1.2, "dashed")
    c.segment(-P, P, color="ink", width=0.4)
    V, A, J, D = ecl(0), ecl(180), ecl(90), ecl(270)
    # the angle epsilon at V, from the equator (toward the east) to the ecliptic
    arc = np.array([V + 0.18 * (math.cos(t) * np.array([0, 1.0, 0]) + math.sin(t) * P)
                    for t in np.radians(np.linspace(0, EPS, 21))])
    c.path(arc, color="ink", width=0.5)
    c.label(arc[10], r"\varepsilon", pos="below", gap=4)      # below the equator: the wedge is thin here
    # the Sun and its motion
    S = ecl(42)
    k.sun(c, c.P(S), r=0.07, ray=0.05)
    c.path(np.array([ecl(l) for l in np.linspace(52, 75, 20)]), color="accent", width=1.2, arrow="->")
    for q, name, pos in ((P, "P", "above"), (V, "V", "below left"), (A, "A", "above right")):
        c.point(q, r=1.6)
        c.label(q, name, pos=pos, gap=2.2)
    c.point(J, r=1.6, color="accent")
    c.point(D, r=1.6, color="accent")
    c.segment(c.P(J), (1.2, 0.55), color="muted", width=0.4)
    c.text((1.2, 0.55), "June solstice", pos="right", gap=1.5)
    c.segment(c.P(D), (-1.2, -0.55), color="muted", width=0.4)
    c.text((-1.2, -0.55), "December solstice", pos="left", gap=1.5)
    e = k.circle3(o, P, 1.0, 361)
    right = e[np.argmax(c.P(e)[:, 0])]
    c.segment(c.P(right), (1.4, -0.25), color="muted", width=0.4)
    c.text((1.4, -0.25), "celestial equator", pos="right", gap=1.5)
    c.segment(c.P(ecl(25)), (0.55, -0.75), color="muted", width=0.4)
    c.text((0.55, -0.75), "ecliptic", pos="right", gap=1.5, color="accent")
