"""A1, Chapter 4, fig:tel-mis-closer. How far the telescopes in space are, against how far the stars are
(mis:tel-space-closer). A log axis of the distance from the ground in kilometres: Hubble at 483 km (nasahubble2026),
the Moon at its mean distance 384 400 km, the point L2 of JWST at 1.50 million km (from a (GM_E / 3 GM_sun)^(1/3)),
the Sun at 1 au and Alpha Centauri, the nearest bright star, at 4.4 light-years (fraknoi2022). Going up to the orbit
of Hubble brings it closer to Alpha Centauri by one part in about 9 x 10^10.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

AU = 1.495978707e8                  # km
GM_SUN, GM_E = 1.32712440018e20, 3.986004418e14
L2 = AU * (GM_E / (3 * GM_SUN)) ** (1 / 3)
LY = 9.4607304725808e12             # km
PLACES = [("Hubble", 483.0, "above"), ("Moon", 384400.0, "below"), ("L2 (JWST)", L2, "above"),
          ("Sun", AU, "below"), ("Alpha Centauri", 4.4 * LY, "above")]
assert round(L2 / 1e6, 2) == 1.50 and round(4.4 * LY / 1e13, 2) == 4.16
assert round(4.4 * LY / 483 / 1e10) == 9

ALT = ("A log axis of the distance from the ground, from 100 kilometres to 10 to the 14 kilometres. Five dots: "
       "Hubble at 483 km, near the left end; the Moon at 384 400 km; the point L2, where JWST orbits, at 1.5 million "
       "km; the Sun at 150 million km; and Alpha Centauri, the nearest bright star, at 4.2 times 10 to the 13 km at "
       "the right end. Each tick of the axis is a factor of 10, and Alpha Centauri is more than 10 ticks beyond "
       "Hubble.")


@figure("a1-04-mis-closer", size=(WIDE, 1.3), aspect="auto", alt=ALT)
def mis_closer(c):
    f = ph.Frame(c, (2.0, 14.0), (-1.0, 1.0))
    c.path([f(2.0, 0), f(14.0, 0)], color="ink", width=style.AXIS, arrow="->")
    for n in range(2, 15):
        c.tick(f(n, 0), (0, 1))
    for n in (2, 5, 8, 11, 14):
        c.label(f(n, 0), rf"10^{{{n}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(f(14.0, 0), "km", pos="right", gap=8)
    for name, d, pos in PLACES:
        x = math.log10(d)
        c.point(f(x, 0), r=2.2, color="accent")
        c.text(f(x, 0), name, pos=pos, gap=5 if pos == "above" else 13)
