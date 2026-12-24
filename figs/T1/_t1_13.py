"""T1, Chapter 13: the data and the models that several figures of the chapter share.

rows(folder, name) reads an extract of data/T1. ab(g) gives the van der Waals constants of a gas from its critical
temperature and pressure (eq:rgs-ab-critical), pvdw(t, v, a, b) the van der Waals pressure and free(t, v, a, b) the
part of the Helmholtz energy that depends on the volume, -RT ln(v - b) - a/v, all in SI units for one mole.
reduced(t, v) is eq:rgs-reduced, and equal_areas(t) the reduced pressure and the two reduced volumes of the Maxwell
construction, found by halving the interval between the minimum and the maximum of the loop.

GASES is the order of the five gases of the chapter with their colours and dashes. Asserted: the constants of carbon
dioxide and the construction at 280 K that the text prints, 5.26 MPa with 81.1 and 267.2 cm3/mol.
"""

import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "T1")
NIST = "nist-webbook-real-gases"
R = 8.314462618                 # J/(mol K)
GASES = [("He", "series1", "solid"), ("H2", "series2", "dashed"), ("N2", "series3", "solid"),
         ("CH4", "series4", "dash dot"), ("CO2", "series5", "solid")]
NAME = {"He": r"\mathrm{He}", "H2": r"\mathrm{H_2}", "N2": r"\mathrm{N_2}", "CH4": r"\mathrm{CH_4}",
        "CO2": r"\mathrm{CO_2}"}
GLASS, FLUID, STEEL = tint("series1", 0.85), tint("series1", 0.6), tint("muted", 0.6)


def rows(folder, name):
    """The rows of data/T1/<folder>/extract/<name>.csv, with the numbers as floats, past the comment line."""
    def num(s):
        try:
            return float(s)
        except ValueError:
            return s
    with open(os.path.join(DATA, folder, "extract", name + ".csv"), encoding="utf-8") as f:
        return [{k: num(v) for k, v in r.items()} for r in csv.DictReader(x for x in f if not x.startswith("#"))]


CRIT = {r["formula"]: r for r in rows(NIST, "constants")}


def ab(g):
    t, p = CRIT[g]["Tc_K"], 1e6 * CRIT[g]["pc_MPa"]
    return 27 * (R * t) ** 2 / (64 * p), R * t / (8 * p)


def pvdw(t, v, a, b):
    return R * t / (v - b) - a / v ** 2


def free(t, v, a, b):
    return -R * t * math.log(v - b) - a / v


def reduced(t, v):
    return 8 * t / (3 * v - 1) - 3 / v ** 2


def halve(f, lo, hi):
    """The zero of f between lo and hi, where f changes its sign once."""
    up = f(hi) > 0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if (f(mid) > 0) == up else (mid, hi)
    return (lo + hi) / 2


def turns(t):
    """The reduced volumes of the minimum and of the maximum of the loop at the reduced temperature t < 1."""
    def slope(v):
        return -24 * t / (3 * v - 1) ** 2 + 6 / v ** 3
    return halve(slope, 0.34, 1.0), halve(slope, 1.0, 40.0)


def equal_areas(t):
    """The reduced pressure of the level line and the reduced volumes of the liquid and of the gas."""
    v1, v2 = turns(t)
    lo, hi = max(reduced(t, v1), 1e-6), reduced(t, v2)

    def ends(p):
        return halve(lambda v: reduced(t, v) - p, 0.334, v1), halve(lambda v: reduced(t, v) - p, v2, 9 * t / p + 9)

    def area(p):
        x, y = ends(p)
        return 8 * t / 3 * math.log((3 * y - 1) / (3 * x - 1)) + 3 / y - 3 / x - p * (y - x)

    p = halve(area, lo * 1.000001, hi * 0.999999)
    return (p, *ends(p))


A_CO2, B_CO2 = ab("CO2")
TC, PC, VC = CRIT["CO2"]["Tc_K"], CRIT["CO2"]["pc_MPa"], 3e6 * B_CO2     # K, MPa, cm3/mol (van der Waals)
assert round(A_CO2, 3) == 0.366 and round(1e6 * B_CO2, 1) == 42.8
_p, _l, _g = equal_areas(280 / TC)
assert round(_p * PC, 2) == 5.26 and round(_l * VC, 1) == 81.1 and round(_g * VC, 1) == 267.2


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def arc(x, y, r, a0, a1, n=24):
    """Points on a circle about (x, y) from the angle a0 to a1, in degrees."""
    return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             y + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


class Isobars:
    """Nitrogen on 21 isobars from 0.1 to 40 MPa: h(p, t) in kJ/mol and t_of(p, h) in K, by straight lines in the table.

    ends(p) gives the temperatures at which the Joule-Thomson coefficient is zero at the pressure p.
    """

    def __init__(self):
        self.p = {}
        for r in rows(NIST, "nitrogen-isobars"):
            self.p.setdefault(r["p_MPa"], []).append((r["T_K"], r["H_kJ_mol"], r["mu_K_MPa"]))
        for v in self.p.values():
            v.sort()

    def h(self, p, t):
        v = self.p[p]
        a, b = next((a, b) for a, b in zip(v, v[1:], strict=False) if a[0] <= t <= b[0] and b[0] > a[0])
        return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0])

    def t_of(self, p, h):
        for a, b in zip(self.p[p], self.p[p][1:], strict=False):
            if a[1] <= h <= b[1] and b[1] > a[1]:
                return a[0] + (b[0] - a[0]) * (h - a[1]) / (b[1] - a[1])
        return None

    def ends(self, p):
        v = [q for q in self.p[p] if isinstance(q[2], float)]
        return [a[0] + (b[0] - a[0]) * a[2] / (a[2] - b[2]) for a, b in zip(v, v[1:], strict=False) if a[2] * b[2] < 0]
