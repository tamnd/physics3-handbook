"""A1, front matter, fig:a1-scale. The distances of the book on one log axis in metres, from the radius of the Earth
to the cosmic microwave background, each with the chapter that measures it.

The values: the radius of the Earth, the nominal equatorial value of IAU 2015 Resolution B3 [@prsa2016]; the mean
distance of the Moon, 384 400 km; the astronomical unit, exact (IAU 2012); the semi-major axis of Neptune, 30.07 au;
Proxima Centauri, parallax 768.07 mas in Gaia DR3, so 1.302 pc; the centre of the Milky Way, 8.2 kpc (GRAVITY
Collaboration 2019); the Andromeda galaxy, about 0.76 Mpc; the Virgo cluster, about 16.5 Mpc; and the surface from
which the cosmic microwave background comes, at a comoving distance of about 14 Gpc today (Planck 2018). The parsec
is 648 000/pi au (IAU 2015). Chapters 2, 3, 6, 10, 11 and 12 give the sources in full.
"""

import math

from phb.figlib import FULL, figure

AU = 149_597_870_700.0
PC = 648_000 / math.pi * AU
assert abs(PC - 3.0857e16) < 0.0001e16

# (distance in m, name, distance in words, chapter, tier of the label: above (+) or below (-) the axis)
ITEMS = [
    (6.3781e6, "radius of the Earth", "6378 km", 2, 1),
    (3.844e8, "the Moon", "384 400 km", 2, -1),
    (AU, "the Sun", "1 au", 3, 1),
    (30.07 * AU, "Neptune", "30 au", 3, -1),
    (PC / 0.76807, "nearest star", "1.3 pc", 6, 1),
    (8.2e3 * PC, "centre of the Milky Way", "8 kpc", 10, -2),
    (0.76e6 * PC, "Andromeda galaxy", "0.76 Mpc", 11, 1),
    (16.5e6 * PC, "Virgo cluster", "16 Mpc", 11, -1),
    (14e9 * PC, "microwave background", "14 Gpc", 12, 2),
]
assert [d for d, *_ in ITEMS] == sorted(d for d, *_ in ITEMS)
LO, HI = 6, 27
assert 10**LO < ITEMS[0][0] and ITEMS[-1][0] < 10**HI
# the gap of the caption: four factors of ten with nothing between Neptune and the nearest star
assert math.log10(ITEMS[4][0] / ITEMS[3][0]) > 3.9

L = 11.4   # length of the axis


def x(d):
    return (math.log10(d) - LO) * L / (HI - LO)


ALT = ("A horizontal axis of distance in metres on a log scale, from 10 to the 6th to 10 to the 27th, with a tick "
       "every factor of 1000. Marked on it from left to right: the radius of the Earth, the Moon, the Sun at 1 au, "
       "Neptune at 30 au, the nearest star at 1.3 pc, the centre of the Milky Way at 8 kpc, the Andromeda galaxy "
       "at 0.76 Mpc, the Virgo cluster at 16 Mpc, and the cosmic microwave background at about 14 Gpc.")


@figure("a1-front-scale", size=(FULL, 2.1), alt=ALT)
def scale(c):
    c.view(-0.6, 12.6, -2.75, 2.4)
    c.path([(0, 0), (L + 0.35, 0)], color="ink", width=0.5, arrow="->")
    c.label((L + 0.35, 0), r"d\ (\mathrm{m})", pos="right", gap=2)
    for d, name, words, _, tier in ITEMS:
        p = (x(d), 0)
        c.point(p, color="accent", r=2.2)
        y = 0.62 + 0.8 * (tier - 1) if tier > 0 else -0.95 + 0.8 * (tier + 1)
        c.segment(p, (p[0], y), color="muted", width=0.4)
        if tier > 0:
            c.text((p[0], y + 0.04), words, pos="above", gap=1, color="muted")
            c.text((p[0], y + 0.42), name, pos="above", gap=1)
        else:
            c.text((p[0], y - 0.04), name, pos="below", gap=1)
            c.text((p[0], y - 0.42), words, pos="below", gap=1, color="muted")
    # the tick labels come last, with a halo, so that a line to a label below the axis passes behind them
    for k in range(LO, HI + 1, 3):
        p = (x(10.0**k), 0)
        c.tick(p, (0, 1))
        c.label(p, f"10^{{{k}}}", pos="below", gap=2.6, tick=True, halo=True)
