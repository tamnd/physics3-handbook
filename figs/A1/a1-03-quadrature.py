"""A1, Chapter 3, fig:kep-quadrature. Copernicus's way to measure the orbit of an outer planet, drawn to scale for
Mars on circular orbits. At opposition the Sun, the Earth and the planet are in a line. The Earth moves faster, and
after a time dt the angle Sun-Earth-planet is a right angle: the planet is at eastern quadrature. In that time the
line Sun-Earth has turned ahead of the line Sun-planet by theta = 360 degrees x dt / T_syn, and in the right triangle
cos(theta) = (1 au)/a (eq:kep-outer-radius). For Mars, a = 1.524 au gives theta = 49.0 degrees and dt = 106 days.
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import WIDE, figure

R = p3.A["Mars"]
TH = math.acos(1 / R)
SYN = p3.synodic(p3.P["Mars"])
DT = math.degrees(TH) / 360 * SYN
PHE = 90 + 360 * DT / p3.YEAR                 # the direction of the Earth at quadrature (opposition at 90 degrees)
PHP = PHE - math.degrees(TH)


def at(r, phi):
    return r * np.array([math.cos(math.radians(phi)), math.sin(math.radians(phi))])


E0, P0 = at(1, 90), at(R, 90)
E1, P1 = at(1, PHE), at(R, PHP)
# the right angle at the Earth, and the numbers of the text
assert abs(np.dot(-E1, P1 - E1)) < 1e-12
assert abs(math.degrees(TH) - 49.0) < 0.05 and abs(DT - 106.0) < 0.3
assert abs(PHP - 90 - 360 * DT / p3.P["Mars"]) < 1e-9

ALT = ("A drawing from above, to scale, of the Sun at the centre with the circular orbits of the Earth, radius 1 au, "
       "and of Mars, radius a. At the top, the Earth and Mars are in a line with the Sun: this is opposition. Arrows "
       "along the orbits, marked 106 days later, lead anticlockwise to a second place of each. There the Earth has "
       "moved further than Mars, and the angle at the Earth between the Sun and Mars is a right angle: this is "
       "eastern quadrature. The angle at the Sun between the Earth and Mars is theta, with cos theta equal to 1 au "
       "divided by a.")


def arc(c, r, a0, a1):
    a = np.radians(np.linspace(a0, a1, 40))
    c.path(np.c_[r * np.cos(a), r * np.sin(a)], color="accent", width=0.8, arrow="->")


@figure("a1-03-quadrature", size=(WIDE, 2.7), alt=ALT)
def quadrature(c):
    for r in (1.0, R):
        c.circle((0, 0), r, color="ink", width=0.5)
    c.circle((0, 0), 0.07, color="accent", width=0.6, fill="accent")
    c.text((0, 0), "Sun", pos="below right", gap=4)
    # opposition
    c.segment((0, 0), P0, color="muted", width=0.5, dash="dashed")
    c.circle(E0, 0.045, color="ink", width=0.5, fill="ink")
    c.circle(P0, 0.05, color="accent", width=0.5, fill="accent")
    c.text(P0, "opposition", pos="above", gap=4)
    # the motion to quadrature
    arc(c, 1.0 - 0.09, 96, PHE - 6)
    arc(c, R + 0.1, 94, PHP - 4)
    # quadrature
    c.segment((0, 0), E1, color="ink", width=0.8)
    c.segment((0, 0), P1, color="ink", width=0.8)
    c.segment(E1, P1, color="accent", width=0.8)
    c.right_angle(E1, (0, 0), P1, s=6)
    c.angle((0, 0), P1, E1, label=r"\theta", r=18)
    c.label(0.5 * E1, r"1\ \mathrm{au}", pos="below", gap=3)
    c.label(0.55 * P1, "a", pos="above right", gap=2)
    c.circle(E1, 0.045, color="ink", width=0.5, fill="ink")
    c.circle(P1, 0.05, color="accent", width=0.5, fill="accent")
    c.text(E1, "Earth", pos="left", gap=4)
    c.text(P1, "Mars", pos="above left", gap=4)
    c.text(at(R + 0.16, 120), "106 days later", pos="above left", gap=1)
