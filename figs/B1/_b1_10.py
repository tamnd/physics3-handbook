"""B1, Chapter 10: the numbers that the figures of the chapter share.

Sunlight: data/B1/solar-g173 (extract/g173.csv, ASTM G173-03): the spectrum above the air (etr), the global light on
a surface tilted 37 degrees toward the Sun at air mass 1.5 (global) and the direct beam (direct), in W/(m^2 nm).

Cones: data/B1/cone-fundamentals (extract/CIE_lms_cf_2deg.csv, CIE 2006 LMS cone fundamentals for 2 degrees, energy
units, each peak 1), 390 to 830 nm in steps of 5 nm; S is not given (NaN) above 615 nm, and is taken as 0 there.

Water and glass: data/E3/refractive-index. Water at 20 degrees C from the Sellmeier formula of Daimon and Masumura
2007 (water-daimon-20C.yml, refractiveindex.info "formula 2", wavelength in micrometres); BK7 from the Schott formula
(n-bk7-schott.yml, same form).

Scattering by air: the optical depth tau = 0.1 (550 nm / lambda)^4 of eq:col-tau, and the air mass of a shell of
height H = 8 km on an Earth of radius R = 6371.0 km, eq:col-air-mass.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "data")
G173 = os.path.join(ROOT, "B1", "solar-g173", "extract", "g173.csv")
LMS = os.path.join(ROOT, "B1", "cone-fundamentals", "extract", "CIE_lms_cf_2deg.csv")


def _g173() -> list[tuple[float, float, float, float]]:
    with open(G173, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(ln for ln in fh if not ln.startswith("#")))
    assert rows[0] == ["wavelength_nm", "etr_W_m2_nm", "global_W_m2_nm", "direct_W_m2_nm"]
    return [tuple(float(v) for v in r) for r in rows[1:]]


SUN = _g173()
assert len(SUN) == 2002


def _integral(col: int, lo: float = 0.0, hi: float = 1e9) -> float:
    pts = [(r[0], r[col]) for r in SUN if lo <= r[0] <= hi]
    return sum((x1 - x0) * (y0 + y1) / 2 for (x0, y0), (x1, y1) in zip(pts, pts[1:]))


ETR_TOTAL = _integral(1)
assert round(ETR_TOTAL, 1) == 1347.9 and round(_integral(2), 1) == 1000.4
assert round(100 * _integral(1, 380, 750) / ETR_TOTAL) == 46
SUN_PEAK = max(SUN, key=lambda r: r[1])
assert SUN_PEAK[0] == 451.0 and round(SUN_PEAK[1], 2) == 2.14


def sun_at(lam: float, col: int = 1) -> float:
    """The column col of G173 at the wavelength lam in nm, by straight lines between the rows."""
    for a, b in zip(SUN, SUN[1:]):
        if a[0] <= lam <= b[0]:
            t = (lam - a[0]) / (b[0] - a[0])
            return a[col] + t * (b[col] - a[col])
    raise ValueError(lam)


def _lms() -> dict[int, tuple[float, float, float]]:
    out = {}
    with open(LMS, newline="", encoding="utf-8") as fh:
        for r in csv.reader(fh):
            lam = int(float(r[0]))
            vals = [float(v) if v.strip().lower() != "nan" and v.strip() else 0.0 for v in r[1:4]]
            vals = [0.0 if math.isnan(v) else v for v in vals]
            out[lam] = tuple(vals)
    return out


CONES = _lms()
assert len(CONES) == 89 and min(CONES) == 390 and max(CONES) == 830
assert [max(CONES, key=lambda k: CONES[k][i]) for i in range(3)] == [570, 545, 445]


def cones(lam: int) -> tuple[float, float, float]:
    return CONES[lam]


# The metamer of ex:col-metamer: a power a at 540 nm and b at 630 nm match L and M of a power 1 at 580 nm.
_L1, _M1, _S1 = cones(540)
_L2, _M2, _ = cones(630)
_LY, _MY, _SY = cones(580)
_det = _L1 * _M2 - _L2 * _M1
MIX_A = (_LY * _M2 - _L2 * _MY) / _det
MIX_B = (_L1 * _MY - _LY * _M1) / _det
assert round(MIX_A, 3) == 0.586 and round(MIX_B, 3) == 1.131
assert round(_LY, 2) == 0.97 and round(_MY, 2) == 0.65 and round(MIX_A * _S1, 4) == 0.0030


def _sellmeier(lam_nm: float, c: list[float]) -> float:
    x2 = (lam_nm / 1000.0) ** 2
    s = 1.0 + c[0]
    for k in range(1, len(c), 2):
        s += c[k] * x2 / (x2 - c[k + 1])
    return math.sqrt(s)


WATER_C = [0, 5.684027565e-1, 5.101829712e-3, 1.726177391e-1, 1.821153936e-2, 2.086189578e-2, 2.620722293e-2,
           1.130748688e-1, 1.069792721e1]
BK7_C = [0, 1.03961212, 0.00600069867, 0.231792344, 0.0200179144, 1.01046945, 103.560653]


def n_water(lam: float) -> float:
    """The index of water at 20 degrees C at the wavelength lam in nm (Daimon and Masumura 2007)."""
    return _sellmeier(lam, WATER_C)


def n_bk7(lam: float) -> float:
    return _sellmeier(lam, BK7_C)


assert round(n_water(589.3), 5) == 1.33335 and round(n_water(700), 5) == 1.33052 and round(n_water(400), 4) == 1.3436
assert round(n_bk7(404.7), 5) == 1.53023 and round(n_bk7(700), 5) == 1.51306


def snell(theta_deg: float, n1: float, n2: float) -> float:
    return math.degrees(math.asin(n1 * math.sin(math.radians(theta_deg)) / n2))


def critical(n: float) -> float:
    return math.degrees(math.asin(1.0 / n))


def least_turn(n: float, apex: float = 60.0) -> float:
    """The least angle in degrees by which a prism of top angle apex turns a ray, from eq:rfr-min-deviation."""
    return 2 * math.degrees(math.asin(n * math.sin(math.radians(apex / 2)))) - apex


assert round(snell(50, 1, 1.333), 1) == 35.1 and round(critical(1.333), 1) == 48.6
assert round(snell(50, 1, n_water(700)), 2) == 35.15 and round(snell(50, 1, n_water(400)), 2) == 34.76
assert round(least_turn(n_bk7(700)), 1) == 38.3 and round(least_turn(n_bk7(404.7)), 1) == 39.8


def tau(lam: float) -> float:
    """The optical depth of clean air straight up, eq:col-tau."""
    return 0.1 * (550.0 / lam) ** 4


R_KM, H_KM = 6371.0, 8.0


def air_mass(z_deg: float) -> float:
    """The air mass of the shell model, eq:col-air-mass."""
    k = R_KM / H_KM * math.cos(math.radians(z_deg))
    return math.sqrt(k * k + 2 * R_KM / H_KM + 1) - k


assert round(air_mass(0), 6) == 1 and round(air_mass(90), 1) == 39.9 and round(air_mass(90) * H_KM) == 319
assert round(tau(450), 3) == 0.223 and round(math.exp(-40 * tau(550)), 4) == 0.0183
