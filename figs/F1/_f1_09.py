"""F1, Chapter 9: the shared numbers, data and fits of the figures of power laws in data.

The earthquakes come from data/F1/usgs-comcat (ComCat, five years 2019 to 2023, magnitude 4.0 or more), the orbits
from data/F1/nasa-planets and the five mammals from data/F1/mammal-bmr. The fits by least squares are computed here,
with asserts against the numbers of the text. The three laws of the figure of one decade and four decades are made up
for the figure, as the text says.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_04 import fit, orbit

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F1")
T95_3 = 3.182                     # Student's t for 3 degrees of freedom, 95 % two-sided


def lg(x: float) -> float:
    return math.log10(x)


def _rows(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


# ------------------------------------------------------------------------------------------ two points: Kepler
EARTH, NEPTUNE = orbit("Earth"), orbit("Neptune")                    # (a in m, T in s)
DLA, DLT = lg(NEPTUNE[0] / EARTH[0]), lg(NEPTUNE[1] / EARTH[1])
SLOPE2 = DLT / DLA
assert abs(DLA - 1.4797) < 5e-5 and abs(DLT - 2.2142) < 5e-5 and abs(SLOPE2 - 1.4963) < 5e-5

# ------------------------------------------------------------------------------------------ five mammals
_BMR = {r["species"]: r for r in _rows(os.path.join(DATA, "mammal-bmr", "extract", "bmr.csv"))}
FIVE = [(name, float(_BMR[sp]["body_mass_g"]) / 1000, float(_BMR[sp]["metabolic_rate_W"]))
        for name, sp in (("mouse", "Mus musculus"), ("rat", "Rattus norvegicus"), ("rabbit", "Oryctolagus cuniculus"),
                         ("person", "Homo sapiens"), ("cow", "Bos taurus"))]              # (name, kg, W)
FX = [lg(m) for _, m, _ in FIVE]
FY = [lg(p) for *_, p in FIVE]
F_B, F_UB, F_A, F_UA = fit(FX, FY)
F_MX = sum(FX) / 5
F_SXX = sum((x - F_MX) ** 2 for x in FX)
F_RES = [y - F_A - F_B * x for x, y in zip(FX, FY)]
F_S = math.sqrt(sum(r * r for r in F_RES) / 3)
assert abs(F_B - 0.7088) < 5e-5 and abs(F_UB - 0.0102) < 5e-5 and abs(F_A - 0.6458) < 5e-5
assert abs(F_UA - 0.0168) < 5e-5 and abs(F_S - 0.0360) < 5e-5 and abs(F_SXX - 12.4317) < 5e-5
assert [round(r, 4) for r in F_RES] == [0.0237, -0.0135, -0.0151, -0.0356, 0.0405]


def band(x: float) -> float:
    """The half width of the 95 % band of the fitted line of the five mammals at log10 m = x."""
    return T95_3 * F_S * math.sqrt(1 / 5 + (x - F_MX) ** 2 / F_SXX)


WHALE = 136000.0                                                     # kg, the blue whale of Chapter 8
assert abs(band(lg(WHALE)) - 0.160) < 5e-4

# ------------------------------------------------------------------------------------------ three laws
def law_power(x):
    return x ** -1.1


def law_lognormal(x):
    """A log-normal density with sigma = 3, scaled to 1 at x = 1."""
    return math.exp(-(math.log(x) ** 2) / 18) / x


def law_cutoff(x):
    """A power law with an exponential cut-off at 50, scaled to 1 at x = 1."""
    return math.exp(-(x - 1) / 50) / x


assert [round(f(10), 4) for f in (law_power, law_lognormal, law_cutoff)] == [0.0794, 0.0745, 0.0835]
assert [round(f(100) * 1e5) for f in (law_power, law_lognormal, law_cutoff)] == [631, 308, 138]

# ------------------------------------------------------------------------------------------ earthquakes
YEARS = 5
_CNT = _rows(os.path.join(DATA, "usgs-comcat", "extract", "counts.csv"))
COUNT = {round(float(r["magnitude"]) * 10): sum(int(r[str(y)]) for y in range(2019, 2024)) for r in _CNT}
M5 = [(r["time_utc"], float(r["latitude_deg"]), float(r["longitude_deg"]), float(r["magnitude"]),
       r["magnitude_type"].lower()) for r in _rows(os.path.join(DATA, "usgs-comcat", "extract", "m5.csv"))]
assert sum(COUNT.values()) == 76783 and len(M5) == 8840 and max(k for k, v in COUNT.items() if v) == 82


def cum(m: float) -> int:
    """The number of earthquakes of magnitude m or more in the five years."""
    return sum(v for k, v in COUNT.items() if k >= round(m * 10))


assert [cum(m) for m in (5, 5.5, 6, 7, 8)] == [8840, 2377, 697, 68, 4]
assert max(COUNT, key=COUNT.get) == 44 and COUNT[44] == 10748
GR_M = [k / 10 for k in range(55, 76)]                               # the fit runs over 5.5 to 7.5
GR_B, GR_UB, GR_A, GR_UA = fit(GR_M, [lg(cum(m) / YEARS) for m in GR_M])
GR_B = -GR_B                                                         # log10 N = a - b M


def gr(m: float) -> float:
    """The fitted number of earthquakes of magnitude m or more in one year."""
    return 10 ** (GR_A - GR_B * m)


assert abs(GR_B - 1.0297) < 5e-5 and abs(GR_UB - 0.0073) < 5e-5 and abs(GR_A - 8.3237) < 5e-5
assert abs(gr(8) - 1.22) < 5e-3 and abs(gr(7) - 13.06) < 5e-3 and abs(gr(5) - 1497) < 1


def moment_share(lo: float, hi: float) -> float:
    """The share of moment magnitudes (types mw...) among the earthquakes from lo to hi."""
    sel = [t for _, _, _, m, t in M5 if lo - 1e-9 <= m < hi - 1e-9]
    return sum(t.startswith("mw") for t in sel) / len(sel)


assert round(moment_share(5.0, 5.5), 2) == 0.52 and round(moment_share(5.5, 9), 2) == 0.94

M6 = [(lon, lat, m) for _, lat, lon, m, _ in M5 if m >= 6.0]
assert len(M6) == 697
BIG = sorted((m, t[:10]) for t, _, _, m, _ in M5 if m >= 8.0)
_YC = {y: {round(float(r["magnitude"]) * 10): int(r[str(y)]) for r in _CNT} for y in range(2019, 2024)}


def year_b(y: int):
    """b and its uncertainty from least squares on the cumulative counts of one year, 5.5 to 7.0."""
    ms = [k / 10 for k in range(55, 71)]
    b, ub, _, _ = fit(ms, [lg(sum(v for k, v in _YC[y].items() if k >= round(m * 10))) for m in ms])
    return -b, ub


YEAR_B = {y: year_b(y) for y in range(2019, 2024)}
assert [round(b, 2) for b, _ in YEAR_B.values()] == [1.13, 1.11, 0.99, 1.01, 0.94]
assert [round(u, 2) for _, u in YEAR_B.values()] == [0.02, 0.01, 0.03, 0.02, 0.02]
_YB = [b for b, _ in YEAR_B.values()]
YEAR_SD = math.sqrt(sum((b - sum(_YB) / 5) ** 2 for b in _YB) / 4)
assert round(YEAR_SD, 2) == 0.08 and round(sorted(u for _, u in YEAR_B.values())[2], 3) == 0.017
