"""A1, Chapter 13, fig:exo-hz. The habitable zone of the Sun (top) and of TRAPPIST-1 (bottom), with the orbits of the
planets, on linear scales of distance; the bottom scale is 30 times larger.

The zone of the Sun runs from 0.99 to 1.70 au (kopparapu2013); for TRAPPIST-1, with L = 0.000553 L_sun
(agol2021), the edges scale by sqrt(L) (eq:exo-hz). The orbits from data/A1/planet-orbits and agol2021 (SOLAR, TR1
of _a1_13.py).

Numbers checked below: the zone of TRAPPIST-1 from 0.023 to 0.040 au (the text); e and f inside it, d and g outside;
planet e gets 65 percent of the flux of the Earth (the text).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

SC = math.sqrt(s.TR1_L)
LO, HI = s.HZ_IN * SC, s.HZ_OUT * SC
assert round(LO, 3) == 0.023 and round(HI, 3) == 0.040, (LO, HI)
A = dict(s.TR1)
assert all(LO < A[k] < HI for k in "ef") and A["d"] < LO and A["g"] > HI
assert round(100 * s.TR1_L / A["e"] ** 2) == 65
INNER = [p for p in s.solar() if p["a"] < 2]

ALT = ("Two strips, each with a scale of distance from its star. Top: the Sun at 0, a shaded band from 0.99 to 1.70 "
       "astronomical units, and dots for Mercury, Venus, the Earth and Mars; the Earth lies at the inner edge of "
       "the band and Mars inside it. Bottom, 30 times larger: TRAPPIST-1 at 0, a shaded band from 0.023 to 0.040 "
       "astronomical units, and dots for its seven planets b to h, from 0.012 to 0.062; e and f lie inside the "
       "band, g a little beyond it.")


def strip(c, y0: float, x1: float, ticks, labels, band, planets, name: str):
    f = ph.Frame(c, (0.0, x1), (-1.0, 1.0), box=(0, y0, 10.0, y0 + 1.2))
    c.path([f(0.0, -1.0), f(x1, -1.0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for x, lab in zip(ticks, labels):
        c.tick(f(x, -1.0), (0, 1))
        c.label(f(x, -1.0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(x1, -1.0) + (0.25, 0), ph.quantity("d", "au"), pos="right", gap=3)
    c.region([f(band[0], -0.6), f(band[1], -0.6), f(band[1], 0.6), f(band[0], 0.6)], color="accent", k=0.7)
    f.point(0.0, 0.0, color="ink", r=3.2)
    c.text(f(0.0, 0.0) + (0, 0.25), name, pos="above right", size="footnotesize")
    for letter, a in planets:
        f.point(a, 0.0, color="ink", r=1.8)
        c.text(f(a, 0.0) + (0, 0.15), letter, pos="above", size="footnotesize")


@figure("a1-13-hz", size=(FULL, 2.4), aspect="auto", alt=ALT)
def hz(c):
    strip(c, 2.1, 2.0, [0, 0.5, 1.0, 1.5, 2.0], ["0", "0.5", "1.0", "1.5", "2.0"], (s.HZ_IN, s.HZ_OUT),
          [(p["letter"], p["a"]) for p in INNER], "Sun")
    strip(c, 0.0, 2.0 / 30, [0, 0.02, 0.04, 0.06], ["0", "0.02", "0.04", "0.06"], (LO, HI), s.TR1, "TRAPPIST-1")
