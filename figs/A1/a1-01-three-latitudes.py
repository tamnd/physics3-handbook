"""A1, Chapter 1, fig:sky-three-latitudes. The celestial sphere at the North Pole, at the equator and at 21 degrees N
(Hanoi), with the daily paths of four stars, of declinations +75, +30, -30 and -75 degrees. The part of each path
below the horizon is dashed.

Each path is the circle of declination delta about the axis of the sky, which stands at the altitude phi in the
north. The program checks the statements of the caption: at the pole no star rises or sets; at the equator each
star is up for half of the turn; at 21 degrees N the star of +75 never sets and the star of -75 never rises
(eq:sky-circumpolar, eq:sky-never-rises).
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure

DECS = (75.0, 30.0, -30.0, -75.0)
PANELS = ((90.0, "North Pole"), (0.0, "equator"), (21.0, "21° N"))


def path(dec, phi, n=241):
    return np.array([k.eq_vec(h, dec, phi) for h in np.linspace(-180, 180, n)])


def up_fraction(dec, phi):
    return float(np.mean(path(dec, phi, 3601)[:-1, 2] > 0))


for d in DECS:
    assert up_fraction(d, 90.0) in (0.0, 1.0)                   # at the pole: never rises or never sets
    assert abs(up_fraction(d, 0.0) - 0.5) < 0.002               # at the equator: up for half of the turn
assert up_fraction(75.0, 21.0) == 1.0 and up_fraction(-75.0, 21.0) == 0.0
assert 0 < up_fraction(30.0, 21.0) < 1 and 0 < up_fraction(-30.0, 21.0) < 1
assert abs((90 - k.PLACES["Hanoi"][0]) - 68.97) < 0.01         # the limit of the caps at Hanoi, 69 degrees

ALT = ("Three spheres side by side, each with the horizon as a thick ellipse and the daily paths of four stars. "
       "(a) At the North Pole the pole P is at the zenith and the paths are circles parallel to the horizon: two "
       "stay above it and two stay below it, dashed. (b) At the equator the pole is on the north point of the "
       "horizon and the paths are upright circles, each cut in half by the horizon: every star is up for half "
       "of the day. (c) At 21 degrees north the pole is 21 degrees above the north point and the paths are "
       "slanted: the path nearest the pole stays above the horizon, the one nearest the south pole stays below "
       "it, and the other two cross it.")


def draw(c, phi):
    o = np.zeros(3)
    Z = np.array([0.0, 0.0, 1.0])
    p = k.vec(phi, 0.0)
    hor = k.circle3(o, Z, 1.0, 361)
    c.region(c.P(hor), color="muted", k=0.88)
    k.outline(c)
    k.front_back(c, hor, color="ink", width=k.HORIZON, back_color="ink", back_dash="solid", back_width=0.4)
    c.segment(-p, p, color="ink", width=0.4)
    # the paths: solid above the horizon, dashed below, in the accent
    for d in DECS:
        pts = path(d, phi)
        up = pts[:, 2] >= 0
        start = 0
        for i in range(1, len(pts) + 1):
            if i == len(pts) or up[i] != up[start]:
                piece = pts[start:min(i + 1, len(pts))]
                if len(piece) >= 2:
                    c.path(piece, color="accent", width=1.0 if up[start] else 0.6,
                           dash="solid" if up[start] else "dashed")
                start = i
    c.point(p, r=1.6)
    c.label(p, "P", pos="above" if phi > 45 or phi < 5 else "above right", gap=2)


@figure("a1-01-three-latitudes", size=(FULL, 2.3), panels=3, view=(-62, 14), alt=ALT)
def three_latitudes(a, b, c):
    for cv, (phi, words) in zip((a, b, c), PANELS):
        draw(cv, phi)
        cv.caption = words
