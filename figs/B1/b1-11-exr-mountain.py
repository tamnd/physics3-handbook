"""B1, Chapter 11, fig:wth-exr-mountain, Exercises (wind over a ridge, the gió Lào). A sketch of damp air crossing a
ridge: it starts at the foot of the windward side, 200 m up, at 27 °C with the dew point 23 °C, climbs over the crest
at 1700 m, rains on the windward slope and comes down to the coast on the far side at 0 m. Not to scale. The
answer of the exercise: the cloud base is 125 m/K x 4 K = 500 m above the foot, at 700 m, where the air is at
22.1 °C; with the moist rate 5 K/km over the 1000 m to the crest it is at 17.1 °C there; it comes down 1700 m at the
dry rate, so it reaches the coast at 33.7 °C."""

import math

from phb.figlib import figure

from _b1_11 import GAMMA_D, cloud_base

FOOT, CREST, COAST = 200.0, 1700.0, 0.0
T0, TD0, MOIST = 27.0, 23.0, 5.0
BASE = FOOT + cloud_base(T0, TD0)
TB = T0 - GAMMA_D * (BASE - FOOT) / 1000
TC = TB - MOIST * (CREST - BASE) / 1000
TL = TC + GAMMA_D * (CREST - COAST) / 1000
assert BASE == 700 and round(TB, 1) == 22.1 and round(TC, 1) == 17.1 and round(TL, 1) == 33.7

K = 1 / 600                      # drawing units per metre of height
RIDGE = [(0.0, FOOT * K), (1.2, FOOT * K), (2.6, 900 * K), (3.6, CREST * K), (4.6, 900 * K), (5.8, 0.0),
         (6.8, 0.0)]

def slope(x):
    """The height of the ground of the windward side at x, in drawing units."""
    (x0, y0), (x1, y1) = RIDGE[1], RIDGE[2]
    return y0 if x <= x0 else y0 + (x - x0) / (x1 - x0) * (y1 - y0)


def arc(cx, cy, r, a0, a1, n=12):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


XB = RIDGE[1][0] + (BASE * K - RIDGE[1][1]) / (RIDGE[2][1] - RIDGE[1][1]) * (RIDGE[2][0] - RIDGE[1][0])
CLOUD = ([(1.3, BASE * K), (XB, BASE * K), RIDGE[2], RIDGE[3], (3.85, 3.05)] + arc(3.5, 3.05, 0.35, 0, 160)
         + arc(2.85, 2.95, 0.4, 20, 170) + arc(2.2, 2.45, 0.5, 40, 180) + arc(1.55, 1.75, 0.45, 70, 200))


ALT = ("A sketch, not to scale, of a mountain ridge seen from the side. On the left the ground is a little raised"
       " and labelled 200 m. Above it are the labels 27 °C and dew point 23 °C. The ridge rises to a crest "
       "labelled 1700 m and falls on the right to the coast, labelled 0 m with a question mark for the "
       "temperature. Arrows show the wind blowing in from the left, over the crest and down the right slope. A "
       "cloud with a flat base and rain lines below it covers the upper part of the left slope up to the crest.")


@figure("b1-11-exr-mountain", size=(4.8, 2.4), alt=ALT)
def mountain(c):
    c.region(RIDGE + [(6.8, -0.15), (0.0, -0.15)], color="ink", k=0.7)
    c.curve(RIDGE, color="ink", width=0.8)
    c.region(CLOUD, color="muted", k=0.85, edge="ink", width=0.6)
    for x in (1.45, 1.65, 1.85, 2.05):
        c.segment((x, BASE * K - 0.06), (x - 0.06, slope(x) + 0.05), color="accent", width=0.6)
    c.arrow((0.2, 0.62), (1.0, 0.62), color="accent", width=1.0)
    c.arrow((3.3, 3.55), (3.9, 3.55), color="accent", width=1.0)
    c.arrow((4.5, 2.2), (5.3, 1.0), color="accent", width=1.0)
    c.arrow((5.8, 0.35), (6.6, 0.35), color="accent", width=1.0)
    c.text((0.6, FOOT * K), "200 m", pos="below")
    c.text((-0.8, 1.42), "27 °C", pos="right")
    c.text((-0.8, 1.12), "dew point 23 °C", pos="right")
    c.point((3.6, CREST * K), r=1.6)
    c.text((3.68, CREST * K - 0.04), "1700 m", pos="right")
    c.text((6.3, -0.17), "0 m, ? °C", pos="below")
    c.text((0.12, 0.62), "wind", pos="left")
    c.view(-0.95, 7.1, -0.5, 3.8)
