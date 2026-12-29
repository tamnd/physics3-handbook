"""B2, Chapter 3: the data and the models that the figures of the chapter share.

The Keeling curve (data/B2/keeling-curve/extract, NOAA GML and Scripps): the monthly means of the carbon dioxide in
dry air at Mauna Loa from March 1958 to December 2025, with the same record after the mean cycle of the seasons is
taken away, and the yearly means from 1959 to 2025, in umol/mol. The spectrum from space
(data/B2/olr-spectrum/extract): one field of view of CrIS on NOAA-20 on 15 April 2025, radiance in mW/(m^2 sr cm^-1)
and brightness temperature in K for each wave number of its three bands. Sunlight above the air and at the ground:
ASTM G173 (data/B1/solar-g173/extract/g173.csv), in W/(m^2 nm).

planck_nu() is the radiance of a black body per unit of wave number in the units of CrIS, bt() its inverse, and
share_below() the share of the power of a black body at wavelengths below lam, from the series of the integral of
Planck's law, which is exact to the precision of the floats.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "data")
KEEL = os.path.join(ROOT, "B2", "keeling-curve", "extract")
CRIS = os.path.join(ROOT, "B2", "olr-spectrum", "extract", "cris-n20-2025-04-15.csv")
G173 = os.path.join(ROOT, "B1", "solar-g173", "extract", "g173.csv")

SIGMA = 5.670e-8                # W m^-2 K^-4
B_WIEN = 2.898e-3               # m K, the constant of Wien of the text
H, C, KB = 6.62607015e-34, 299792458.0, 1.380649e-23
C2 = H * C / KB                 # m K, 0.014388
T_SUN, T_E, T_S = 5772.0, 255.4, 288.0
F = 241.2                       # W/m^2, the absorbed sunlight of the text


def rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


# ---------------------------------------------------------------------------------------------- Planck
def planck_lam(lam: float, t: float) -> float:
    """The spectral radiance per unit of wavelength (any constant factor left out), lam in m."""
    return lam ** -5 / math.expm1(C2 / (lam * t))


def planck_nu(nu: float, t: float) -> float:
    """The radiance of a black body per unit of wave number nu (cm^-1), in mW/(m^2 sr cm^-1)."""
    n = 100.0 * nu
    return 2 * H * C ** 2 * n ** 3 / math.expm1(C2 * n / t) * 1e5


def bt(nu: float, rad: float) -> float:
    """The brightness temperature (K) of the radiance rad (mW/(m^2 sr cm^-1)) at the wave number nu (cm^-1)."""
    n = 100.0 * nu
    return C2 * n / math.log1p(2 * H * C ** 2 * n ** 3 * 1e5 / rad)


def share_below(lam: float, t: float) -> float:
    """The share of the power of a black body at the temperature t that lies at wavelengths below lam (m)."""
    x = C2 / (lam * t)
    s = sum(math.exp(-n * x) / n * (x ** 3 + 3 * x ** 2 / n + 6 * x / n ** 2 + 6 / n ** 3) for n in range(1, 400))
    return 15 / math.pi ** 4 * s


assert round(B_WIEN / T_SUN * 1e6, 3) == 0.502 and round(B_WIEN / T_E * 1e6, 2) == 11.35
assert round(B_WIEN / T_S * 1e6, 2) == 10.06 and round((T_SUN / T_E) ** 4 / 1e5, 2) == 2.61
assert round(100 * share_below(4e-6, T_SUN), 1) == 99.0 and round(100 * (1 - share_below(4e-6, T_E)), 2) == 99.96
assert round(100 * (1 - share_below(4e-6, T_S)), 2) == 99.86
assert round(100 * (share_below(13e-6, T_E) - share_below(8e-6, T_E)), 1) == 27.1
assert round(100 * (share_below(13e-6, T_S) - share_below(8e-6, T_S)), 1) == 31.2
assert abs(bt(900.0, planck_nu(900.0, 298.0)) - 298.0) < 1e-9

# ---------------------------------------------------------------------------------------------- Keeling
MONTHLY = [(float(r["decimal_date"]), float(r["co2_umol_mol"]), float(r["deseason_umol_mol"]), int(r["year"]),
            int(r["month"])) for r in rows(os.path.join(KEEL, "co2-monthly-1958-2025.csv"))]
ANNUAL = {int(r["year"]): float(r["co2_umol_mol"]) for r in rows(os.path.join(KEEL, "co2-annual-1959-2025.csv"))}
assert len(MONTHLY) == 814 and MONTHLY[0][1] == 315.71 and (MONTHLY[0][3], MONTHLY[0][4]) == (1958, 3)
assert (MONTHLY[-1][3], MONTHLY[-1][4]) == (2025, 12) and ANNUAL[2025] == 427.35 and ANNUAL[1959] == 315.98
assert ANNUAL[2024] == 424.61
assert round((ANNUAL[1969] - ANNUAL[1959]) / 10, 2) == 0.86 and round((ANNUAL[2025] - ANNUAL[2015]) / 10, 2) == 2.63


def season() -> list[float]:
    """The mean of monthly minus deseasonalized value for each month of the year, over 2015 to 2024."""
    out = []
    for m in range(1, 13):
        v = [co2 - des for _, co2, des, y, mm in MONTHLY if mm == m and 2015 <= y <= 2024]
        assert len(v) == 10
        out.append(sum(v) / 10)
    return out


SEASON = season()
assert SEASON.index(max(SEASON)) == 4 and SEASON.index(min(SEASON)) == 8
assert 6.0 < max(SEASON) - min(SEASON) < 7.5

# ---------------------------------------------------------------------------------------------- CrIS
CR = [(r["band"], float(r["wavenumber_cm-1"]), float(r["radiance_mW_m-2_sr-1_cm"]), float(r["bt_K"]))
      for r in rows(CRIS)]
BANDS = {b: [(nu, rad, t) for bb, nu, rad, t in CR if bb == b] for b in ("LW", "MW", "SW")}
assert len(CR) == 2211 and all(abs(bt(nu, rad) - t) < 0.02 for _, nu, rad, t in CR)


def bt_range(lo: float, hi: float) -> tuple[float, float]:
    v = [t for _, nu, _, t in CR if lo <= nu <= hi]
    return min(v), max(v)


# ---------------------------------------------------------------------------------------------- G173
SUN = [tuple(float(v) for v in (r["wavelength_nm"], r["etr_W_m2_nm"], r["global_W_m2_nm"])) for r in rows(G173)]


def integral(col: int, lo: float = 0.0, hi: float = 1e9) -> float:
    pts = [(r[0], r[col]) for r in SUN if lo <= r[0] <= hi]
    return sum((x1 - x0) * (y0 + y1) / 2 for (x0, y0), (x1, y1) in zip(pts, pts[1:]))


assert len(SUN) == 2002 and round(integral(1), 1) == 1347.9 and round(integral(2), 1) == 1000.4
assert round(100 * integral(2) / integral(1)) == 74


def binned(col: int, lo: float, hi: float, step: float) -> list[tuple[float, float]]:
    """The mean of column col over bins of width step (nm) from lo to hi, as (micrometres, value)."""
    out, x = [], lo
    while x < hi:
        v = [r[col] for r in SUN if x <= r[0] < x + step]
        if v:
            out.append(((x + step / 2) / 1000, sum(v) / len(v)))
        x += step
    return out


# ---------------------------------------------------------------------------------------------- layer drawings
def layer_flows(c, sun: str, up: str, lay_up: str, lay_down: str, through: str | None = None,
                ts: str | None = None, ta: str | None = None, eps: str | None = None):
    """The drawing of one layer over a surface, in units of the drawing (aspect equal): the sunlight coming down to
    the surface, the infrared of the surface going up to the layer (and, for a grey layer, on through it), and the
    infrared of the layer going up and down. Each label is math."""
    c.region([(0, -0.3), (6, -0.3), (6, 0), (0, 0)], color="ink", k=0.75)
    c.region([(0, 2.0), (6, 2.0), (6, 2.25), (0, 2.25)], color="series1", k=0.7)
    c.text((-0.1, -0.15), "surface", pos="left")
    c.text((-0.1, 2.12), "layer", pos="left")
    c.text((3.0, 4.0), "space", pos="center")
    c.arrow((0.6, 3.85), (0.6, 0.05), color="series2", width=1.6)
    c.label((0.65, 1.0), sun, pos="right", color="series2")
    c.arrow((2.1, 0.05), (2.1, 1.97), color="series1", width=1.6)
    c.label((2.15, 1.0), up, pos="right", color="series1")
    if through:
        c.arrow((2.1, 2.28), (2.1, 3.7), color="series1", width=0.9)
        c.label((2.15, 3.0), through, pos="right", color="series1")
    c.arrow((4.5, 2.28), (4.5, 3.7), color="series1", width=1.6)
    c.label((4.55, 3.0), lay_up, pos="right", color="series1")
    c.arrow((4.5, 1.97), (4.5, 0.05), color="series1", width=1.6)
    c.label((4.55, 1.0), lay_down, pos="right", color="series1")
    if ts:
        c.label((6.1, -0.15), ts, pos="right")
    if ta:
        c.label((6.1, 2.12), ta, pos="right")
    if eps:
        c.label((6.1, 2.55), eps, pos="right")
