"""B2, Chapter 3, Sections 4 to 6: the data and the models of the figures of forcing and warming.

The fit of the Keeling curve (eq:ghg-keeling-fit) by least squares to the monthly means at Mauna Loa, March 1958 to
December 2025 (data/B2/keeling-curve). The air of the Law Dome ice cores, 84 samples dated by the age of the air from
1006 to 1978 (data/B2/keeling-curve, refs/etheridge2001). The effective radiative forcings of the report of 2021 for
each year from 1750 to 2019 and their 5 to 95 percent ranges in 2019 (data/B2/ar6-erf, refs/smith2021). The yearly
means of GISTEMP v4, 1880 to 2025, and their 95 percent uncertainty up to 2020 (data/B2/gistemp, refs/gistemp2026,
refs/lenssen2024). The one-box model of eq:ghg-response, stepped each month from 1750 with a mixed layer of 70 m.
The feedbacks of the report of 2021, Table 7.10 (p. 978), in the sign of the book. The simulated sky lab of
Section 6 (tbl:ghg-lab-band, tbl:ghg-lab-runs).
"""

from __future__ import annotations

import math
import os

import numpy as np

from _b2_03 import MONTHLY, ROOT, rows

ERF = os.path.join(ROOT, "B2", "ar6-erf", "extract")
GIS = os.path.join(ROOT, "B2", "gistemp", "extract")
LAW = os.path.join(ROOT, "B2", "keeling-curve", "extract", "law-dome-co2-1006-1978.csv")

SIGMA = 5.670e-8
YEAR = 3.156e7                  # s
CA = 2.93e8                     # J/(m^2 K), a mixed layer of 70 m (eq:ebl-ca)
LAM_C, KAPPA_O = 1.16, 0.84     # W/(m^2 K)

# ---------------------------------------------------------------------------------------------- the Keeling fit
T = np.array([m[0] for m in MONTHLY])
CO2 = np.array([m[1] for m in MONTHLY])
TAU = T - 2000.0
_A = np.vstack([np.ones_like(T), TAU, TAU ** 2] +
               [f(2 * math.pi * k * T) for k in (1, 2) for f in (np.cos, np.sin)]).T
P, *_ = np.linalg.lstsq(_A, CO2, rcond=None)
FIT = _A @ P
TREND = P[0] + P[1] * TAU + P[2] * TAU ** 2
MISFIT = CO2 - FIT
assert (round(P[0], 2), round(P[1], 3), round(P[2], 5)) == (369.52, 1.873, 0.01345)
assert round(math.hypot(P[3], P[4]), 2) == 2.83 and round(math.hypot(P[5], P[6]), 2) == 0.80
assert round(float(np.sqrt(np.mean(MISFIT ** 2))), 2) == 0.81 and round(float(np.max(np.abs(MISFIT))), 1) == 2.4
assert round(369.52 + 25 * 1.873 + 625 * 0.01345, 2) == 424.75 and abs(P[0] + 25 * P[1] + 625 * P[2] - 424.75) < 0.02

# ---------------------------------------------------------------------------------------------- Law Dome
LAWDOME = sorted((float(r["air_age_ad"]), float(r["co2_umol_mol"])) for r in rows(LAW))
assert len(LAWDOME) == 84 and LAWDOME[0][0] == 1006 and LAWDOME[-1][0] == 1978
_old = [c for y, c in LAWDOME if y < 1800]
assert len(_old) == 27 and (min(_old), max(_old)) == (274.3, 283.9)
assert dict(LAWDOME)[1747] == 276.9 and dict(LAWDOME)[1749] == 277.2

# ---------------------------------------------------------------------------------------------- forcings
_e = rows(os.path.join(ERF, "erf-best-1750-2019.csv"))
TOTAL = {int(r["year"]): float(r["total"]) for r in _e}
assert len(TOTAL) == 270 and min(TOTAL) == 1750 and max(TOTAL) == 2019
RANGE19 = {r["cause"]: tuple(float(r[k]) for k in ("best_w_m2", "pc05_w_m2", "pc95_w_m2"))
           for r in rows(os.path.join(ERF, "erf-2019-range.csv"))}
assert [round(v, 2) for v in RANGE19["co2"]] == [2.16, 1.90, 2.41]
assert [round(RANGE19[k][0], 2) for k in ("ch4", "n2o", "other_wmghg", "o3", "aerosol")] == \
    [0.54, 0.21, 0.41, 0.47, -1.06]
assert [round(v, 2) for v in RANGE19["total_anthropogenic"]] == [2.72, 1.96, 3.48]


def mean(d: dict, y0: int, y1: int) -> float:
    return sum(d[y] for y in range(y0, y1 + 1)) / (y1 - y0 + 1)


assert round(mean(TOTAL, 2010, 2019) - mean(TOTAL, 1880, 1900), 2) == 2.42

# ---------------------------------------------------------------------------------------------- GISTEMP
_g = {int(r["year"]): float(r["anomaly_k"]) for r in rows(os.path.join(GIS, "gistemp-annual-1880-2025.csv"))}
_base = mean(_g, 1880, 1900)
GISTEMP = {y: v - _base for y, v in _g.items()}
CI95 = {int(r["year"]): float(r["ci95_k"]) for r in rows(os.path.join(GIS, "gistemp-ci95-1880-2020.csv"))}
assert len(GISTEMP) == 146 and len(CI95) == 141 and max(CI95) == 2020
assert round(mean(GISTEMP, 2010, 2019), 2) == 1.03 and round(GISTEMP[2019], 2) == 1.20
assert max(GISTEMP, key=GISTEMP.get) == 2024 and round(GISTEMP[2024], 2) == 1.50
assert round(CI95[1880], 2) == 0.11 and round(CI95[2019], 2) == 0.04


def box(lam: float) -> dict[int, float]:
    """eq:ghg-response stepped each month from rest in 1750, forced by the total forcing since 1750, counted from the
    mean of 1880 to 1900 of the model."""
    t, out = 0.0, {}
    for y in range(1750, 2020):
        df = TOTAL[y] - TOTAL[1750]
        for _ in range(12):
            t += (df - lam * t) / CA * YEAR / 12
        out[y] = t
    b = mean(out, 1880, 1900)
    return {y: v - b for y, v in out.items() if y >= 1880}


BOX_LAM = box(LAM_C)
BOX_DEEP = box(LAM_C + KAPPA_O)
assert round(mean(BOX_LAM, 2010, 2019), 2) == 1.69 and round(mean(BOX_DEEP, 2010, 2019), 2) == 1.08

# ---------------------------------------------------------------------------------------------- feedbacks
# (name, value in the sign of the book, very likely range); Table 7.10 of the report gives the opposite sign.
FEEDBACKS = [("Planck", 3.22, (3.0, 3.4)), ("water vapour and lapse rate", -1.30, (-1.5, -1.1)),
             ("ice and snow", -0.35, (-0.60, -0.10)), ("clouds", -0.42, (-0.94, 0.10)),
             ("plants and chemistry", 0.01, (-0.25, 0.27))]
LAM_SUM = (1.16, (0.51, 1.81))
assert round(sum(v for _, v, _ in FEEDBACKS), 2) == LAM_SUM[0]

# ---------------------------------------------------------------------------------------------- the sky lab
# tbl:ghg-lab-band: the black-body power in the window from 8 to 14 micrometres, -50 to 40 C in steps of 10.
BAND = [37.1, 47.7, 60.3, 74.8, 91.5, 110.4, 131.6, 155.1, 181.0, 209.3]


def m_b(tc: float) -> float:
    """M_b of the table at tc (C), by straight lines between its rows."""
    i = min(int((tc + 50) // 10), 8)
    x0 = -50 + 10 * i
    return BAND[i] + (BAND[i + 1] - BAND[i]) * (tc - x0) / 10


def magnus(tc: float) -> float:
    return 6.1094 * math.exp(17.625 * tc / (tc + 243.04))


EPS_SET = 0.95
# tbl:ghg-lab-runs: (air, dew point, straight up, at 30 degrees), C; nights first, then the mornings after them.
RUNS = [(26, 21, 0.0, 15.6), (27, 21, 0.6, 15.9), (22, 15, -17.0, 3.1), (23, 15, -16.3, 3.9),
        (17, 8, -35.4, -12.0), (18, 8, -33.7, -11.0)]
NIGHT = [True, False, True, False, True, False]


def lab(run):
    ta, td, up, at30 = run
    mba = m_b(ta)
    lz = EPS_SET * m_b(up) + (1 - EPS_SET) * mba
    return magnus(td), lz / mba


LAB = [lab(r) for r in RUNS]
assert [round(e, 2) for e, _ in LAB[::2]] == [24.82, 17.02, 10.71]
assert [round(1 - z, 3) for _, z in LAB] == [0.335, 0.338, 0.477, 0.478, 0.607, 0.599]
_ne = [e for (e, _), n in zip(LAB, NIGHT) if n]
_nz = [z for (_, z), n in zip(LAB, NIGHT) if n]
SLOPE, ICPT = np.polyfit(_ne, _nz, 1)
assert round(SLOPE, 3) == 0.019 and round(ICPT, 2) == 0.19
