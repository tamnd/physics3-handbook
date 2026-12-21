"""A1, Chapter 1, fig:sky-sphere. The celestial sphere of an observer O at the latitude phi in the north: the
horizon, the zenith Z, the celestial poles P and P', the celestial equator, the meridian through Z and the poles,
the points N, E, S and W of the horizon, and the turning of the sky from east to west.

The drawing is a sphere in space seen from outside, for phi = 40 degrees (any northern latitude gives the same
picture). The axis makes the angle phi with the horizon (eq:sky-pole-altitude); the equator is the great circle
at right angles to it, and it meets the horizon at E and W.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure

PHI = 40.0
p = k.vec(PHI, 0.0)                          # the north celestial pole, at the altitude phi in the north
Z = np.array([0.0, 0.0, 1.0])
N, S, E, W = k.vec(0, 0), k.vec(0, 180), k.vec(0, 90), k.vec(0, 270)
# the pole is at the altitude phi, the equator meets the meridian 90 - phi above the south point
assert abs(math.degrees(math.asin(p[2])) - PHI) < 1e-9
assert abs(k.altaz(0.0, 0.0, PHI)[0] - (90 - PHI)) < 1e-9
# the equator meets the horizon at the east and the west points (H = -90 and +90)
assert np.allclose(k.eq_vec(-90.0, 0.0, PHI), E, atol=1e-9) and np.allclose(k.eq_vec(90.0, 0.0, PHI), W, atol=1e-9)

ALT = ("A sphere seen from outside, with the observer O at its centre. A tilted circle through the centre is the "
       "horizon, with the north, east, south and west points N, E, S and W on it; the ground below it is shaded. "
       "The zenith Z is at the top. The axis of the sky runs through O from the south celestial pole P' below the "
       "horizon to the north celestial pole P, which stands at the angle phi above the north point. The celestial "
       "equator is a dashed great circle at right angles to the axis, through E and W. The meridian is the great "
       "circle through N, Z, P and S. An arrow along the path of a star shows the sky turning from east to west.")


@figure("a1-01-sphere", size=(FULL, 3.3), view=(-30, 16), alt=ALT)
def sphere(c):
    o = np.zeros(3)
    hor = k.circle3(o, Z, 1.0, 361)
    # the ground: a light grey disk under the horizon
    c.region(c.P(hor), color="muted", k=0.88)
    k.outline(c)
    k.front_back(c, hor, color="ink", width=k.HORIZON)
    k.front_back(c, k.circle3(o, E, 1.0, 361), color="ink", width=k.CIRCLE)                # the meridian
    eq = np.array([k.eq_vec(h, 0.0, PHI) for h in np.linspace(-180, 180, 361)])
    k.front_back(c, eq, dash="dashed")                                                     # the equator
    # the axis of the sky through O, and the plumb line to the zenith
    c.segment(-p, p, color="ink", width=k.CIRCLE)
    c.segment(o, Z, color="muted", width=0.4, dash="dashed")
    c.segment(o, N, color="muted", width=0.4)
    # the angle phi of the pole above the north point
    arc = [math.cos(math.radians(t)) * N + math.sin(math.radians(t)) * Z for t in np.linspace(0, PHI, 30)]
    c.path(np.array(arc) * 0.32, color="ink", width=0.5)
    mid = 0.32 * (math.cos(math.radians(PHI / 2)) * N + math.sin(math.radians(PHI / 2)) * Z)
    c.label(mid, r"\phi", pos="right", gap=1.5)
    # the turning of the sky: part of the daily path of a star of declination 25 degrees, from east to west
    path = np.array([k.eq_vec(h, 25.0, PHI) for h in np.linspace(-75, -35, 40)])
    c.path(path, color="accent", width=1.2, arrow="->")
    # the points
    for q, name, pos, gap in ((o, "O", "left", 2.2), (Z, "Z", "above", 7), (p, "P", "above right", 4),
                              (-p, "P'", "below left", 2.2)):        # Z and P sit by the outline: a wider gap
        c.point(q, color="ink", r=1.6)
        c.label(q, name, pos=pos, gap=gap)
    for q, name, pos in ((N, "N", "right"), (S, "S", "left"), (E, "E", "below"), (W, "W", "above left")):
        c.point(q, color="ink", r=1.6)
        c.text(q, name, pos=pos, gap=2.2)
    # the names of the circles, outside the sphere with a short leader line
    def name(at, to, words, pos):
        c.segment(c.P(at), to, color="muted", width=0.4)
        c.text(to, words, pos=pos, gap=1.5)
    name(k.eq_vec(-130.0, 0.0, PHI), (1.35, -0.45), "celestial equator", "right")
    name(k.vec(0, 165), (-1.45, -0.55), "horizon", "left")
    name(k.vec(55, 180), (-1.45, 0.75), "meridian", "left")
    name(p, (1.35, 0.95), "north celestial pole", "right")
    name(-p, (1.35, -1.0), "south celestial pole", "right")
    name(Z, (-1.2, 1.15), "zenith", "left")
