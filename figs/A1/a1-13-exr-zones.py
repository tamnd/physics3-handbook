"""A1, Chapter 13, fig:exo-exr-zones (exr:exo-zones). The habitable zones of three stars of 0.20, 1.0 and 25 solar
luminosities, on one logarithmic scale of distance from 0.1 to 20 au, with the orbits of the planets of the Solar
System on the row of the Sun.

The edges scale as sqrt(L) (eq:exo-hz) from 0.99 and 1.70 au for the Sun (kopparapu2013; HZ_IN, HZ_OUT of
_a1_13.py). The figure shows no numbers on the edges, since the exercise asks for them.

Numbers checked below: the edges 0.443 to 0.760 au, 0.99 to 1.70 au and 4.95 to 8.5 au (the answer).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

STARS = [(0.20, r"0.20\,L_\odot"), (1.0, r"1.0\,L_\odot"), (25.0, r"25\,L_\odot")]
EDGES = [(s.HZ_IN * math.sqrt(lum), s.HZ_OUT * math.sqrt(lum)) for lum, _ in STARS]
assert [(round(a, 3), round(b, 3)) for a, b in EDGES] == [(0.443, 0.760), (0.99, 1.70), (4.95, 8.5)], EDGES
PL = [p for p in s.solar() if p["a"] < 20]

ALT = ("Three rows, one for each star, on one logarithmic scale of distance from 0.1 to 20 astronomical units. "
       "A shaded bar on each row marks the habitable zone. For the star of 0.20 solar luminosities the bar lies a "
       "little inside half an astronomical unit and short of 1; for the Sun it runs from about 1 to 1.7, with dots "
       "for the orbits of Mercury, Venus, the Earth, Mars, Jupiter and Saturn; for the star of 25 solar "
       "luminosities it lies from about 5 to 8.5.")


@figure("a1-13-exr-zones", size=(FULL, 1.7), aspect="auto", alt=ALT)
def exr_zones(c):
    f = ph.Frame(c, (-1.0, math.log10(20)), (-0.6, 2.6), box=(0, 0, 10.0, 2.6))
    ticks = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20]
    x1 = math.log10(20)
    c.path([f(-1.0, -0.6), f(x1, -0.6) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for x in ticks:
        c.tick(f(math.log10(x), -0.6), (0, 1))
        c.label(f(math.log10(x), -0.6), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(x1, -0.6) + (0.25, 0), ph.quantity("d", "au"), pos="right", gap=3)
    for row, ((lum, name), (lo, hi)) in enumerate(zip(STARS, EDGES)):
        y = 2 - row
        c.region([f(math.log10(lo), y - 0.25), f(math.log10(hi), y - 0.25), f(math.log10(hi), y + 0.25),
                  f(math.log10(lo), y + 0.25)], color="accent", k=0.65)
        c.label(f(-1.0, y), name, pos="right", size="footnotesize")
    for p in PL:
        f.point(math.log10(p["a"]), 1, color="ink", r=1.6)
        c.text(f(math.log10(p["a"]), 1.3), p["letter"], pos="above", size="footnotesize")
