"""A1, Chapter 3, fig:kep-elongation-geometry. Copernicus's way to measure the orbit of an inner planet, drawn to scale
for Venus. At the greatest elongation the line of sight from the Earth touches the orbit of the planet, so the angle
at the planet between the Sun and the Earth is a right angle. In the right triangle Sun-planet-Earth the side
Sun-planet is a and the hypotenuse Sun-Earth is 1 au, so a = sin(eps_max) in au (eq:kep-inner-radius).

The orbit of Venus has the radius 0.723 au of the helper _a1_03; the greatest elongation is then 46.3 degrees.
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import WIDE, figure

R = p3.A["Venus"]
E = np.array([0.0, -1.0])
EPS = math.asin(R)
# the tangent point on the eastern side (on the left, as seen from the Earth that looks up the page at the Sun)
V = E + math.cos(EPS) * np.array([-math.sin(EPS), math.cos(EPS)])
assert abs(np.linalg.norm(V) - R) < 1e-12 and abs(np.dot(V, V - E)) < 1e-12
assert abs(math.degrees(EPS) - 46.33) < 0.01

ALT = ("A drawing to scale, seen from above. The Sun is at the centre of a circle, the orbit of Venus, of radius a. "
       "The Earth is below the Sun at a distance of 1 au. A line of sight from the Earth touches the orbit of Venus "
       "on the left at the point where Venus is at its greatest eastern elongation. The lines from the Sun to Venus, "
       "from Venus to the Earth and from the Earth to the Sun make a triangle with a right angle at Venus. The angle "
       "at the Earth between the Sun and Venus is the greatest elongation, epsilon max. A second dashed line of "
       "sight touches the orbit on the right, at the greatest western elongation.")


@figure("a1-03-elongation-geometry", size=(WIDE, 2.6), alt=ALT)
def elongation_geometry(c):
    c.circle((0, 0), R, color="ink", width=0.5)
    a = np.radians(np.linspace(232, 308, 40))
    c.path(np.c_[np.cos(a), np.sin(a)], color="muted", width=0.5, dash="dashed")
    # the two lines of sight that touch the orbit; the western one is dashed
    W = np.array([-V[0], V[1]])
    c.segment(E, E + 1.3 * (V - E), color="accent", width=0.8)
    c.segment(E, E + 1.3 * (W - E), color="muted", width=0.5, dash="dashed")
    c.segment(E, (0, 0), color="ink", width=0.8)
    c.segment((0, 0), V, color="ink", width=0.8)
    c.right_angle(V, E, (0, 0), s=6)
    c.angle(E, (0, 0), V, r=16)
    u = (V - E) / np.linalg.norm(V - E)
    c.label(E + 0.2 * u, r"\varepsilon_\mathrm{max}", pos="left", gap=4)
    c.label(0.5 * V, "a", pos="above left", gap=2)
    c.label(np.array([0.0, -0.5]), r"1\ \mathrm{au}", pos="right", gap=3)
    c.circle((0, 0), 0.05, color="accent", width=0.6, fill="accent")
    c.text((0, 0), "Sun", pos="above right", gap=4)
    c.circle(E, 0.035, color="ink", width=0.6, fill="ink")
    c.text(E, "Earth", pos="below", gap=4)
    c.circle(V, 0.03, color="accent", width=0.6, fill="accent")
    c.text(V, "Venus", pos="left", gap=5)
    c.text(E + 1.3 * (V - E), "line of sight", pos="left", gap=3, color="accent")
    c.text((0, R), "orbit of Venus", pos="above", gap=3)
    c.text(np.array([math.cos(math.radians(302)), math.sin(math.radians(302))]), "orbit of the Earth",
           pos="right", gap=4, color="muted")
