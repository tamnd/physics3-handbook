"""A1, Chapter 3, fig:kep-configurations. The configurations of the planets, seen from above the north pole of the
ecliptic, not to scale: the Sun S, the Earth E on its orbit, the orbit of an inner planet and the orbit of an outer
planet, all moving anticlockwise. An inner planet is at inferior conjunction between the Earth and the Sun, at
superior conjunction behind the Sun, and at its greatest elongations where the line of sight from the Earth touches
its orbit. An outer planet is at opposition on the far side of the Earth from the Sun, at conjunction behind the Sun,
and at quadrature where the angle Sun-Earth-planet is 90 degrees.

Seen from the Earth, which looks up the page at the Sun, east is on the left: the Sun moves along the ecliptic toward
the left, anticlockwise about the Earth. So the greatest eastern elongation and the eastern quadrature are on the left.
"""

import math

import numpy as np

import _a1_01 as k
import _a1_03 as p3
from phb.figlib import FULL, figure

RI, RO = 0.52, 1.55                  # the radii of the inner and outer orbits (the Earth at 1), not to scale
E = np.array([0.0, -1.0])
AL = math.acos(RI)                   # the angle at the Sun between the Earth and the tangent point
GEE = RI * np.array([-math.sin(AL), -math.cos(AL)])
GWE = RI * np.array([math.sin(AL), -math.cos(AL)])
QX = math.sqrt(RO ** 2 - 1)
EQ, WQ = np.array([-QX, -1.0]), np.array([QX, -1.0])
# the line of sight to a greatest elongation is at right angles to the radius; a quadrature is 90 degrees from the Sun
assert abs(np.dot(GEE, GEE - E)) < 1e-12 and abs(np.dot(-E, EQ - E)) < 1e-12
assert abs(np.linalg.norm(EQ) - RO) < 1e-12

ALT = ("A drawing from above, not to scale. The Sun is at the centre, with three circles round it: a small orbit of an "
       "inner planet, the orbit of the Earth, and a large orbit of an outer planet. The Earth is at the bottom of its "
       "orbit. The inner planet is marked at four places: inferior conjunction, between the Earth and the Sun; "
       "superior conjunction, behind the Sun; and the greatest eastern and western elongations, on the left and on "
       "the right, where lines from the Earth touch the small orbit. The outer planet is marked at opposition, below "
       "the Earth; at conjunction, behind the Sun; and at eastern and western quadrature, on the left and on the "
       "right, level with the Earth. Arrows show that all the planets move anticlockwise.")


def mark(c, p, words, pos, color="accent", gap=3.0):
    c.circle(p, 0.04, color=color, width=0.6, fill=color)
    c.text(p, words, pos=pos, gap=gap)


@figure("a1-03-configurations", size=(FULL, 3.5), alt=ALT)
def configurations(c):
    for r, color in ((RI, "ink"), (1.0, "ink"), (RO, "ink")):
        c.circle((0, 0), r, color=color, width=0.5)
        # the sense of motion: a short arrow on the orbit at the upper left
        a = np.radians(np.linspace(118, 132, 12))
        c.path(np.c_[r * np.cos(a), r * np.sin(a)], color="ink", width=0.8, arrow="->")
    k.sun(c, (0, 0), r=0.07, ray=0.05)
    c.text((0, 0), "Sun", pos="above right", gap=6)
    c.circle(E, 0.05, color="ink", width=0.6, fill="ink")
    c.text(E, "Earth", pos="below right", gap=3)
    # the lines of sight from the Earth
    for q in (GEE, GWE):
        c.segment(E, E + 1.35 * (q - E), color="muted", width=0.4, dash="dashed")
    for q in (EQ, WQ):
        c.segment(E, q, color="muted", width=0.4, dash="dashed")
    c.segment(E, (0, RO), color="muted", width=0.4, dash="dashed")
    c.segment(E, (0, -RO), color="muted", width=0.4, dash="dashed")
    c.right_angle(GEE, E, (0, 0), s=4.5)
    c.right_angle(E, EQ, (0, 0), s=4.5)
    # the inner planet
    mark(c, (0, -RI), "inferior conjunction", "right", gap=3)
    mark(c, (0, RI), "superior conjunction", "below right", gap=2)
    mark(c, GEE, "greatest eastern elongation", "left", gap=4)
    mark(c, GWE, "greatest western elongation", "right", gap=4)
    # the outer planet
    mark(c, (0, -RO), "opposition", "below", color="ink")
    mark(c, (0, RO), "conjunction", "above", color="ink")
    mark(c, EQ, "eastern quadrature", "below left", color="ink")
    mark(c, WQ, "western quadrature", "below right", color="ink")
    k.not_to_scale(c, (1.75, -1.6))
