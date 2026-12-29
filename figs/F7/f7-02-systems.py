"""F7, Chapter 2, fig:nas-systems, Section 1. Two arrangements of the same motions, not to scale. Left: Copernicus
(1543), the Sun at the centre. Right: Tycho's system, redrawn from his page 158 (Dreyer, Opera omnia IV, 1922,
p. 158): the Earth at the centre, the Moon and the Sun about it, and the five planets about the Sun. The circle of
Mars cuts the circle of the Sun and encloses the Earth.

The two panels show one moment. With the Sun at the origin the Earth is at r_E and Mars at r_P; with the Earth at
the origin the Sun is at -r_E and Mars at -r_E + r_P. The accent arrow from the Earth to Mars is r_P - r_E in both.
The radii are chosen for the drawing: the Earth 0.75, Mars 1.0, Mercury 0.3, Venus 0.5, Jupiter 1.35, Saturn 1.65."""

import math

from phb.figlib import figure

R = {"Mercury": 0.3, "Venus": 0.5, "Mars": 1.0, "Jupiter": 1.35, "Saturn": 1.65}
RE, RMOON = 0.75, 0.13
AE, AM = math.radians(180), math.radians(120)
EARTH = (RE * math.cos(AE), RE * math.sin(AE))     # Copernicus: the Earth, seen from the Sun
MARS = (R["Mars"] * math.cos(AM), R["Mars"] * math.sin(AM))
SUN_T = (-EARTH[0], -EARTH[1])                     # Tycho: the Sun, seen from the Earth
MARS_T = (SUN_T[0] + MARS[0], SUN_T[1] + MARS[1])
STARS_C, STARS_T = 1.9, RE + R["Saturn"] + 0.2
# the arrow from the Earth to Mars is the same vector in both panels
assert abs((MARS[0] - EARTH[0]) - MARS_T[0]) < 1e-12 and abs((MARS[1] - EARTH[1]) - MARS_T[1]) < 1e-12
# Tycho's circle of Mars encloses the Earth and cuts the circle of the Sun
assert R["Mars"] > RE and abs(R["Mars"] - RE) < RE < R["Mars"] + RE and R["Venus"] < RE

ALT = ("Two panels side by side. The left panel is labelled Copernicus 1543 and has the Sun at the centre, with "
       "circles for Mercury, Venus, the Earth with a small circle of the Moon, Mars, Jupiter and Saturn around it. "
       "The right panel is labelled Tycho 1588 and has the Earth at the centre with a small circle for the Moon and "
       "a larger circle for the Sun around the Earth. On the Sun's circle sits the Sun, with small circles for "
       "Mercury and Venus around it and larger circles for Mars, Jupiter and Saturn around it. The circle of Mars "
       "crosses the circle of the Sun and encloses the Earth. Both panels have an outer ring labelled stars. The "
       "points of the Sun, the Earth and Mars are labelled, and in each panel an accent arrow runs from the Earth "
       "to Mars.")


def ring(c, r, outside=False):
    c.circle((0, 0), r, color="muted", width=0.6, dash="dashed")
    if outside:
        c.text((r * math.cos(math.radians(50)), r * math.sin(math.radians(50))), "stars", pos="above right", gap=2)
    else:
        c.text((0, r), "stars", pos="below", gap=2)


@figure("f7-02-systems", size=(5.3, 2.9), panels=2, share=False, ratios=(1, 1.3), alt=ALT)
def systems(a, b):
    # Copernicus
    ring(a, STARS_C, outside=True)
    for name, r in R.items():
        a.circle((0, 0), r, color="ink", width=0.5)
    a.circle((0, 0), RE, color="ink", width=0.5)
    a.circle(EARTH, RMOON, color="ink", width=0.4)
    a.point((0, 0), color="ink", r=2.6)
    a.text((0, 0), "Sun", pos="below", gap=3, halo=True)
    a.point(EARTH, color="ink", r=1.8)
    a.text(EARTH, "Earth", pos="below left", gap=3, halo=True)
    a.point(MARS, color="ink", r=1.8)
    a.text(MARS, "Mars", pos="above left", gap=2, halo=True)
    a.arrow(EARTH, MARS, color="accent", width=0.9)
    a.text((0, STARS_C + 0.1), "Copernicus 1543", pos="above", gap=2)
    a.view(-STARS_C - 0.15, STARS_C + 0.15, -STARS_C - 0.15, STARS_C + 0.55)
    # Tycho
    ring(b, STARS_T)
    b.circle((0, 0), RMOON + 0.05, color="ink", width=0.4)
    b.circle((0, 0), RE, color="ink", width=0.5)
    for name, r in R.items():
        b.circle(SUN_T, r, color="ink", width=0.5)
    b.point((0, 0), color="ink", r=1.8)
    b.text((0, 0), "Earth", pos="below left", gap=3, halo=True)
    b.point(SUN_T, color="ink", r=2.6)
    b.text(SUN_T, "Sun", pos="below right", gap=3, halo=True)
    b.point(MARS_T, color="ink", r=1.8)
    b.text(MARS_T, "Mars", pos="above right", gap=2, halo=True)
    b.arrow((0, 0), MARS_T, color="accent", width=0.9)
    b.text((0, STARS_T + 0.1), "Tycho 1588", pos="above", gap=2)
    b.view(-STARS_T - 0.15, STARS_T + 0.15, -STARS_T - 0.15, STARS_T + 0.6)
