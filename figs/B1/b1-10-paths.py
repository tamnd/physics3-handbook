"""B1, Chapter 10, fig:col-paths, Section 2 (the path through the air), eq:col-air-mass. A cap of the Earth (radius
6371 km) under the observer, with a shell of air drawn 80 km thick, ten times the 8 km of the model, at equal scales
in x and y. The ray from the Sun overhead crosses the shell straight down; the ray from the Sun on the horizon
skims the ground. The true lengths (8 km and 319 km, from _b1_10.air_mass) are written on the rays. Coordinates in
km, with y measured from the observer."""

import math

from phb.figlib import figure

from _b1_10 import H_KM, R_KM, air_mass

ALT = ("A wide, gently curved band, the air, lies over a shaded cap of the Earth. A dot on top of the Earth is "
       "labelled you. A vertical arrow comes straight down through the band to the dot, labelled Sun overhead and "
       "8 km. A horizontal arrow comes from the left, enters the band far away where the band meets the line, and "
       "runs along the band to the dot, labelled Sun on the horizon and 319 km.")

R, SH = R_KM, 10 * H_KM
X_IN = -math.sqrt((R + SH) ** 2 - R ** 2)
assert round(air_mass(90) * H_KM) == 319


def cap(r, x0=-1250, x1=300, n=120):
    return [(x0 + (x1 - x0) * k / n, math.sqrt(r * r - (x0 + (x1 - x0) * k / n) ** 2) - R) for k in range(n + 1)]


@figure("b1-10-paths", size=(5.2, 1.9), alt=ALT)
def paths(c):
    ground = cap(R)
    c.region(ground + [(300, -260), (-1250, -260)], color="muted", k=0.7)
    c.region(cap(R + SH) + ground[::-1], color="accent", k=0.85)
    c.curve(ground, color="ink", width=1.0)
    c.curve(cap(R + SH), color="muted", width=0.6)
    c.point((0, 0))
    c.text((0, 0), "you", pos="below right")
    c.arrow((0, SH + 110), (0, 0), color="accent", width=1.2)
    c.text((0, SH + 110), "Sun overhead", pos="above")
    c.label((0, SH / 2), r"8\,\mathrm{km}", pos="right")
    c.arrow((X_IN - 160, 0), (0, 0), color="accent", width=1.2)
    c.text((X_IN - 160, 24), "Sun on the horizon", pos="above right")
    c.label((X_IN / 2, 0), r"319\,\mathrm{km}", pos="above")
    c.text((-250, 45), "air", pos="center")
    c.text((150, -150), "Earth", pos="center")
    c.view(-1260, 320, -260, SH + 160)
