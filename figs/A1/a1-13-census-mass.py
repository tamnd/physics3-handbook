"""A1, Chapter 13, fig:exo-census-mass. The mass of each confirmed planet with a measured mass and a known period,
against its period, on logarithmic axes, coloured by the method that found it, with the planets of the Solar System
marked by letters.

From data/A1/exoplanet-archive (the table pscomppars of the NASA Exoplanet Archive, read on 23 December 2026):
the planets found by transit, wobble (radial velocity), microlensing and imaging, with pl_orbper and pl_bmasse,
leaving out the masses of the kind "M-R relationship", which are estimated from the radius and not measured. For
the wobble the mass is mostly the minimum mass. The axes run from 0.1 to 10^7 days and from 0.03 to 30 000 Earth
masses; one planet, COCONUTS-2 b, with a period of 4.0e8 days, lies beyond the right edge and is left out. The
Solar System from SOLAR of _a1_13.py.

Numbers checked below: 2987 planets (transit 1742, wobble 1206, imaging 27, microlensing 12), 2986 of them drawn;
of the planets found by the wobble before 2001, 43 in all, 10 have periods shorter than 10 days (the text of
sec:exo-census).
"""

import math
from collections import Counter

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

COL = {"Transit": "series1", "Radial Velocity": "series2", "Microlensing": "series3", "Imaging": "series4"}
NAME = {"Transit": "transit", "Radial Velocity": "wobble", "Microlensing": "microlensing", "Imaging": "imaging"}
ROWS = [r for r in s.archive() if r["discoverymethod"] in COL and r["pl_orbper"] != "" and r["pl_bmasse"] != ""
        and r["pl_bmassprov"] != "M-R relationship"]
CNT = Counter(r["discoverymethod"] for r in ROWS)
assert len(ROWS) == 2987 and [CNT[m] for m in COL] == [1742, 1206, 12, 27], CNT
X0, X1, Y0, Y1 = -1.0, 7.0, math.log10(0.03), math.log10(3e4)
DRAW = [r for r in ROWS if X0 <= math.log10(r["pl_orbper"]) <= X1]
assert len(DRAW) == 2986 and all(Y0 <= math.log10(r["pl_bmasse"]) <= Y1 for r in DRAW)
EARLY = [r for r in s.archive() if r["discoverymethod"] == "Radial Velocity" and r["disc_year"] < 2001]
assert len(EARLY) == 43 and sum(1 for r in EARLY if r["pl_orbper"] < 10) == 10

BELOW = ("Venus", "Uranus")                  # letters set below their circles, clear of the others

ALT = ("A graph of the mass of planets, from 0.03 to 30 000 Earth masses, against the period from 0.1 to 10 million "
       "days, both on logarithmic axes, with about 3000 coloured dots. Transit planets, the most numerous, fill the "
       "left half, from a few Earth masses to a few thousand, at periods under about 100 days, with a crowd of hot "
       "Jupiters near 300 Earth masses and 3 days. Wobble planets spread from a few days to a few thousand days and "
       "from a few Earth masses up, rising to the right. Microlensing planets lie near a few thousand days. Imaged "
       "planets lie at the top right, heavier than Jupiter, at periods of thousands to millions of days. Open "
       "circles with letters mark the planets of the Solar System, from Mercury at the bottom left to Neptune at the "
       "right; the Earth and Venus lie where few dots are.")


@figure("a1-13-census-mass", size=(FULL, 3.4), aspect="auto", alt=ALT)
def census_mass(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 10.0, 5.6))
    xt = list(range(-1, 8))
    yt = [-1, 0, 1, 2, 3, 4]
    f.axes("P", "m", "d", r"M_\oplus", xticks=xt, xticklabels=[f"10^{{{k}}}" for k in xt], yticks=yt,
           yticklabels=[f"10^{{{k}}}" for k in yt], grid=True)
    for m in ("Transit", "Radial Velocity", "Microlensing", "Imaging"):
        for r in DRAW:
            if r["discoverymethod"] == m:
                f.point(math.log10(r["pl_orbper"]), math.log10(r["pl_bmasse"]), color=COL[m], r=0.9)
    for p in s.solar():
        q = f(math.log10(p["P"]), math.log10(p["m"]))
        c.point(q, color="ink", hollow=True, r=2.6)
        if p["name"] == "Jupiter":
            lab = f(4.55, 2.75)
            c.path([q + (0.08, 0.05), lab + (-0.12, -0.05)], color="ink", width=style.CONSTR)
            c.text(lab, p["letter"], pos="right", size="small", gap=0.5)
        else:
            c.text(q, p["letter"], pos="below" if p["name"] in BELOW else "right", size="small", gap=3.5)
    for j, m in enumerate(COL):
        p = f(5.0, 0.75 - 0.5 * j)                    # between the grid lines, clear of U and N
        c.point(p, color=COL[m], r=2.2)
        c.text(p + (0.15, 0), NAME[m], pos="right", size="footnotesize")
