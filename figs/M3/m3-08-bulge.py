"""M3, Chapter 8, fig:gyr-bulge. Why the axis of the Earth turns, drawn as a schematic. (a) The Earth cut through its
axis, with the bulge of the equator made far larger than it is, the axis tilted 23.44 degrees from the normal of the
orbit, toward the Sun (or the Moon), which is far off in the plane of the orbit. The Sun pulls the near half of the
bulge harder (F_1) than the far half (F_2); the two pulls turn the equator toward the plane of the orbit, a torque
tau about the centre that points out of the page, square to the spin L along the axis. (b) The sky round the pole K
of the ecliptic, seen from the north: the pole K_M of the orbit of the Moon is 5.145 degrees from K and goes round it
backward (clockwise here) once in 18.6 years; the axis P of the Earth is 23.44 degrees from K and goes round it the
same way once in about 25 700 years (refs/petit2010.yaml, data/M3/iau-precession: 50.38" a year), and nods about its
mean place on a small ellipse once in 18.6 years (much enlarged; it is 9.2" by 6.8")."""

import json
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style

EPS, IM = 23.44, 5.145  # the tilt of the axis and of the orbit of the Moon, degrees
FIT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M3",
                                  "iau-precession", "extract", "fit.json")))
assert round(FIT["eps0_arcsec"] / 3600, 2) == EPS and round(FIT["node_period_yr"], 1) == 18.6
assert abs(FIT["precession_period_yr"] - 25700) < 100

ALT = ("(a) The Earth cut in half through its axis, drawn as a flattened oval with the bulge of the equator shaded "
       "outside a dashed circle. The axis is tilted 23.44 degrees from the upright normal of the orbit, and the "
       "spin L points along it. Far to the right, in the plane of the orbit, is the Sun or the Moon. Arrows toward "
       "it pull the near half of the bulge, a long arrow F1, and the far half, a short arrow F2. At the centre a "
       "dot in a circle marks the torque tau, out of the page. (b) The sky round the pole K of the ecliptic. A small "
       "circle of radius 5.145 degrees about K is the path of the pole of the Moon's orbit, once in 18.6 years. A "
       "large circle of radius 23.44 degrees is the path of the axis P, once in about 25 700 years. Both arrows go "
       "clockwise. At P a small ellipse shows the nodding about the mean place.")


def ellipse(c0, a, b, ang, n=120):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    x, y = a * np.cos(t), b * np.sin(t)
    return np.stack([c0[0] + ca * x - sa * y, c0[1] + sa * x + ca * y], axis=1)


@figure("m3-08-bulge", size=(FULL, 2.6), panels=2, share=False, ratios=(1.3, 1.0), alt=ALT)
def bulge(c, d):
    A, B = 1.0, 0.74
    u = np.array([math.sin(math.radians(EPS)), math.cos(math.radians(EPS))])  # the axis
    e = np.array([u[1], -u[0]])  # the equator, toward the Sun
    sun = np.array([4.0, 0.0])
    c.path([(-1.7, 0), sun - (0.3, 0)], color="muted", width=style.CONSTR)
    c.label(sun - (0.4, 0), r"\text{orbit plane}", pos="above left", color="mutedtext", size="small", gap=2)
    c.polygon(ellipse((0, 0), A, B, -EPS), fill="ink!14", color="ink", width=style.CURVE)
    c.circle((0, 0), B, color="muted", width=style.CONSTR, dash="dashed", fill="white")
    c.path([-A * e, A * e], color="muted", width=style.CONSTR, dash="dotted")
    c.path([-1.35 * u, -B * u], color="ink", width=style.CTRL, dash="dashed")
    c.path([(0, 0), (0, 1.75)], color="muted", width=style.CTRL, dash="dashed")
    c.arrow(0.16 * u, 1.65 * u, color="ink", width=style.VECTOR)
    c.label(1.65 * u, r"\mathbf{L}", pos="right", gap=2)
    c.arc((0, 0), 1.3, 90 - EPS, 90, color="ink", width=style.CTRL)
    c.label(1.3 * np.array([math.cos(math.radians(90 - EPS / 2)), math.sin(math.radians(90 - EPS / 2))]),
            r"23.44^\circ", pos="above left", size="small", gap=1)
    c.circle(sun, 0.28, color="ink", width=style.VECTOR, fill="ink!30")
    c.label(sun - (0, 0.28), r"\text{Sun or Moon}", pos="below", size="small", gap=2)
    near, far = 0.86 * A * e, -0.86 * A * e
    for p, k, name, at, pos in ((near, 0.85, r"F_1", 0.85 * e + 0.6 * np.array([1, 0]), "below"),
                                (far, 0.45, r"F_2", -1.1 * e, "above left")):
        v = (sun - p) / np.linalg.norm(sun - p)
        c.arrow(p, p + k * v, color="accent", width=style.VECTOR)
        c.label(at, name, pos=pos, color="accent", size="small", gap=2)
        c.point(p, r=1.4)
    # the torque about the centre, out of the page: a dot in a circle
    c.circle((0, 0), 0.1, color="accent", width=style.VECTOR, fill="white")
    c.point((0, 0), r=1.0, color="accent")
    c.label((0, 0), r"\boldsymbol{\tau}", pos="below left", color="accent", gap=5)
    c.caption = "the pull on the bulge"

    R, r = 2.0, 2.0 * IM / EPS
    d.circle((0, 0), R, color="ink", width=style.CTRL)
    d.arc((0, 0), R, 300, 340, color="ink", width=style.VECTOR, arrow="<-")
    d.circle((0, 0), r, color="accent", width=style.CTRL)
    d.arc((0, 0), r, 320, 20, color="accent", width=style.VECTOR, arrow="<-")
    d.point((0, 0), r=1.6)
    d.label((0, 0), "K", pos="right", gap=3)
    km = r * np.array([math.cos(math.radians(250)), math.sin(math.radians(250))])
    d.point(km, r=1.5, color="accent")
    d.path([(0, 0), km], color="accent", width=style.CONSTR)
    d.label(km, r"K_\mathrm{M}", pos="below", color="accent", gap=3)
    d.label(r * np.array([math.cos(math.radians(150)), math.sin(math.radians(150))]), r"18.6\ \mathrm{yr}",
            pos="above left", color="accent", size="small", gap=2)
    d.label(km, r"5.145^\circ", pos="left", color="accent", size="small", gap=4)
    p = R * np.array([math.cos(math.radians(60)), math.sin(math.radians(60))])
    d.path([(0, 0), p], color="muted", width=style.CONSTR, dash="dashed")
    d.label(0.55 * p, r"23.44^\circ", pos="above left", size="small", gap=2)
    rad = p / R
    d.polygon(ellipse(p, 0.26, 0.19, math.degrees(math.atan2(rad[1], rad[0]))), color="accent",
              width=style.CTRL)
    d.point(p, r=1.2, hollow=True)
    d.point(p + 0.26 * rad, r=1.7)
    d.label(p + 0.26 * rad, "P", pos="above right", gap=2)
    q = R * np.array([math.cos(math.radians(320)), math.sin(math.radians(320))])
    d.label(q, r"25\,700\ \mathrm{yr}", pos="below right", size="small", gap=3)
    d.caption = "the poles round the ecliptic pole"
