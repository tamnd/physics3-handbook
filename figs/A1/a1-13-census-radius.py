"""A1, Chapter 13, fig:exo-census-radius. The radius of each planet found by its transit against its period, on
logarithmic axes, with the planets of the Solar System marked by letters.

From data/A1/exoplanet-archive (pscomppars, read on 23 December 2026): the planets with the discovery method
Transit and with pl_orbper and pl_rade. The Solar System from SOLAR of _a1_13.py.

Numbers checked below: 4802 planets, with periods from 0.11 to 3650 days and radii from 0.31 to 29.3 Earth radii;
the gap of the radius valley shows: fewer planets from 1.6 to 2.0 Earth radii than from 1.2 to 1.6 or from 2.0 to
2.5.
"""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_13 as s

ROWS = [r for r in s.archive() if r["discoverymethod"] == "Transit" and r["pl_orbper"] != "" and r["pl_rade"] != ""]
P = [r["pl_orbper"] for r in ROWS]
R = [r["pl_rade"] for r in ROWS]
assert len(ROWS) == 4802 and 0.11 < min(P) and max(P) < 3651 and 0.30 < min(R) and max(R) < 29.4


def count(lo: float, hi: float) -> int:
    return sum(1 for x in R if lo <= x < hi)


assert count(1.6, 2.0) < min(count(1.2, 1.6), count(2.0, 2.5))
X0, X1, Y0, Y1 = -1.0, 5.0, math.log10(0.3), math.log10(30.0)

BELOW = ("Venus", "Uranus")                  # letters set below their circles, clear of the others

ALT = ("A graph of the radius of planets found by transit, from 0.3 to 30 Earth radii, against the period from 0.1 "
       "to 100 000 days, both on logarithmic axes, with about 4800 dots. Most dots lie between 1 and 4 Earth radii "
       "at periods of 1 to 100 days, thinning a little near 1.8 Earth radii. A separate group of hot Jupiters lies "
       "near 10 to 20 Earth radii at periods of 1 to 10 days. Few dots lie beyond 300 days. Open circles with "
       "letters mark the planets "
       "of the Solar System, far to the right of most dots, from the Earth near 1 Earth radius and 365 days to "
       "Jupiter near 11 Earth radii and 4300 days.")


@figure("a1-13-census-radius", size=(FULL, 3.0), aspect="auto", alt=ALT)
def census_radius(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 10.0, 4.8))
    xt = list(range(-1, 6))
    ticks = [0.3, 1, 3, 10, 30]
    f.axes("P", r"R_\mathrm{p}", "d", r"R_\oplus", xticks=xt, xticklabels=[f"10^{{{k}}}" for k in xt],
           yticks=[math.log10(y) for y in ticks], yticklabels=[str(y) for y in ticks], grid=True)
    for x, y in zip(P, R):
        f.point(math.log10(x), math.log10(y), color="series1", r=0.9)
    for p in s.solar():
        q = f(math.log10(p["P"]), math.log10(p["r"]))
        c.point(q, color="ink", hollow=True, r=2.6)
        c.text(q, p["letter"], pos="below" if p["name"] in BELOW else "right", size="small", gap=3.5)
