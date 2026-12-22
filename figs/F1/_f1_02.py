"""F1, Chapter 2: the shared numbers, data and drawings of the figures of orders of magnitude.

The rungs of the ladders are the values of section 3 of the chapter, from the sources that it cites. The bodies of the
solar system come from data/F1/nasa-planets. The lab numbers are the simulated readings of lab:oom-pinhole-sun, with
the fit by least squares computed here. ladder() draws a ladder: one log axis with a tick at each power of ten, a
number at every few powers, and the named things on stems above the axis.
"""

from __future__ import annotations

import csv
import math
import os

from phb.figlib import style

from _f1_01 import pow10

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F1")
AU = 1.495978707e11


# ------------------------------------------------------------------------------------------ the data
def bodies():
    """The rows of nasa-planets: name -> (parent, mass in kg, radius in m, density in kg/m^3, a in m, period in d)."""
    out = {}
    with open(os.path.join(DATA, "nasa-planets", "extract", "planets.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(line for line in fh if not line.startswith("#")):
            a = float(r["a_km"]) * 1e3 if r["a_km"] else None
            p = float(r["period_d"]) if r["period_d"] else None
            out[r["body"]] = (r["parent"], float(r["mass_kg"]), float(r["radius_km"]) * 1e3,
                              float(r["density_kg_m3"]), a, p)
    return out


BODIES = bodies()
assert len(BODIES) == 16 and BODIES["Earth"][1] == 5.97e24 and BODIES["Sun"][2] == 6.957e8

# ------------------------------------------------------------------------------------------ the ladders (SI values)
LENGTHS = [("proton", 1.7e-15), ("atom", 1e-10), ("cell", 1e-5), ("person", 1.7), ("Earth", 2 * BODIES["Earth"][2]),
           ("Sun", 2 * BODIES["Sun"][2]), ("Milky Way", 1e21), ("observable universe", 8.8e26)]
T_UNIVERSE = 13.787e9 * 365.25 * 86400                          # planck2020
TIMES = [("top quark", 4.6e-25), ("light across an atom", 1e-10 / 299792458), ("green light", 550e-9 / 299792458),
         ("heartbeat", 60 / 70), ("day", 86400.0), ("year", 365.25 * 86400), ("human life", 2.5e9),
         ("age of the universe", T_UNIVERSE)]
M_SUN = BODIES["Sun"][1]
MASSES = [("electron", 9.1093837e-31), ("proton", 1.67262192e-27), ("grain of sand", 1.73e-7), ("person", 70.0),
          ("Earth", BODIES["Earth"][1]), ("Sun", M_SUN), ("Milky Way", 1.3e12 * M_SUN)]
ENERGIES = [("photon of green light", 6.62607015e-34 * 299792458 / 550e-9), ("food calorie", 4184.0),
            ("food of a day", 1e7), ("Trinity", 24.8 * 4.184e12), ("Sun in one second", 3.828e26),
            ("supernova", 1e44)]
assert abs(T_UNIVERSE - 4.351e17) < 1e14 and abs(MASSES[-1][1] - 2.585e42) < 1e39
assert abs(ENERGIES[0][1] - 3.612e-19) < 1e-22 and abs(ENERGIES[3][1] - 1.038e14) < 1e11

# the constants of the Bohr radius and the Planck length
HBAR, G, C, ME, E, EPS0 = 1.054571817e-34, 6.67430e-11, 299792458.0, 9.1093837139e-31, 1.602176634e-19, 8.8541878188e-12
A0 = 4 * math.pi * EPS0 * HBAR**2 / (ME * E**2)
LP = math.sqrt(HBAR * G / C**3)
assert abs(A0 - 5.2918e-11) < 1e-14 and abs(LP - 1.6163e-35) < 1e-38

# ------------------------------------------------------------------------------------------ the lab (simulated)
LAB_L = [0.50, 1.00, 1.50, 2.00]               # m
LAB_D = [5.5, 10.0, 15.0, 19.0]                # mm


def fit(xs, ys):
    """The line y = a + b x by least squares: (a, b, sa, sb, s), with s the scatter about the line."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    s2 = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2)
    return a, b, math.sqrt(s2 * (1 / n + mx * mx / sxx)), math.sqrt(s2 / sxx), math.sqrt(s2)


P_FIT, THETA_FIT, SP, ST, _ = fit(LAB_L, LAB_D)               # mm, mm/m
THETA_TRUE = 2 * BODIES["Sun"][2] / AU * 1000                   # mm/m
assert round(THETA_FIT, 2) == 9.10 and round(ST, 2) == 0.26 and round(P_FIT, 1) == 1.0 and round(SP, 1) == 0.4
assert round(THETA_TRUE, 2) == 9.30


# ------------------------------------------------------------------------------------------ the drawing of a ladder
def ladder(c, lo, hi, dec, every, items, unit="", rows=(0.3, 0.55, 0.8), color="ink", x0=0.0, numbers=None):
    """A log axis from 10^lo to 10^hi with dec inches for each power of ten, a number at each power in `every` steps
    from lo (or at the powers in `numbers`), and the items (value, words, row, color[, pos]) on stems above the axis,
    row an index into rows and pos the side of the words at the top of the stem (above by default). Returns the
    function from a value to x."""

    def x(v):
        return x0 + dec * (math.log10(v) - lo)

    c.path([(x0 - 0.05, 0), (x(10.0**hi) + 0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(lo, hi + 1):
        c.tick((x(10.0**k), 0), (0, 1), length=3, color="muted")
    for k in numbers if numbers is not None else range(lo, hi + 1, every):
        c.tick((x(10.0**k), 0), (0, 1), length=6)
        c.label((x(10.0**k), 0), pow10(k), pos="below", gap=4)
    if unit:
        c.text((x(10.0**hi) + 0.14, 0), unit, pos="right")
    for v, words, row, col, *side in items:
        h = rows[row]
        c.path([(x(v), 0), (x(v), h)], color="muted", width=style.CONSTR)
        c.point((x(v), 0), color=col or color, r=1.9)
        c.text((x(v), h), words, pos=side[0] if side else "above", gap=1.5, color=col or color)
    return x
