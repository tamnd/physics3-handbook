"""Q1, Chapter 3, part 3: the shared numbers of the figures of the heat capacity of solids and of the filament lab.

The heat capacities come from data/Q1/weber1875-diamond (Weber's diamond, as Einstein tabulated it) and
data/Q1/janaf-heat-capacities (copper and lead). The tungsten table is data/Q1/forsythe-worthing1925, Table I-C of
Forsythe and Worthing (1925). The readings of the lab are simulated, not measured: they come from a model of a torch
bulb of 2.5 V and 0.3 A whose filament follows that table, with 3 percent of the power lost to the leads at the rating
and random errors of 0.2 percent in each reading.
"""

from __future__ import annotations

import math

from _q1_03 import C2, rows

R3 = 3 * 8.314462618            # J/(mol K), 3R


def einstein(x: float) -> float:
    """Einstein's heat capacity over 3R at x = Theta_E/T: x^2 e^x/(e^x - 1)^2 (1 at x = 0)."""
    if x < 1e-6:
        return 1.0
    return x * x * math.exp(-x) / (-math.expm1(-x)) ** 2


def weber() -> list[tuple[float, float]]:
    """Weber's diamond: T (K) and C (J/(mol K))."""
    return [(float(r["T_K"]), float(r["C_J_mol_K"])) for r in rows("weber1875-diamond", "diamond")]


def solid(formula: str) -> list[tuple[float, float]]:
    """JANAF C_p of solid copper or lead: T (K) and C_p (J/(mol K))."""
    return [(float(r["T_K"]), float(r["Cp_J_molK"])) for r in rows("janaf-heat-capacities", "solids")
            if r["formula"] == formula]


def theta_from(t: float, c: float) -> float:
    """The Einstein temperature for which the curve passes through the point (t, c), by bisection."""
    lo, hi = 1e-4, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if einstein(mid) > c / R3 else (lo, mid)
    return t * (lo + hi) / 2


def sumsq(theta: float, pts) -> float:
    return sum((c - R3 * einstein(theta / t)) ** 2 for t, c in pts)


def theta_fit(pts) -> float:
    """The least-squares Einstein temperature, with equal weights, by a search for the minimum."""
    lo, hi = 800.0, 1800.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if sumsq(a, pts) < sumsq(b, pts) else (a, hi)
    return (lo + hi) / 2


THETA_D = theta_fit(weber())                   # diamond, the fit
THETA_CU = theta_from(*solid("Cu")[0])         # copper, from its point at 100 K
THETA_PB = theta_from(*solid("Pb")[0])         # lead, from its point at 100 K
assert f"{THETA_D:.1f}" == "1296.0" and f"{THETA_CU:.1f}" == "235.7" and f"{THETA_PB:.1f}" == "50.2"


def tungsten() -> list[tuple[float, float, float]]:
    """Forsythe and Worthing: T (K), R' (1e-6 ohm) and W' (W) of the wire 1 cm long and 1 cm thick."""
    return [(float(r["T_K"]), float(r["R_1e-6_ohm"]), float(r["W_W"]))
            for r in rows("forsythe-worthing1925", "tungsten")]


def interp(xs, ys, x: float) -> float:
    """Straight-line interpolation in a table, and extrapolation from the first or last two rows."""
    k = 0
    while k < len(xs) - 2 and x > xs[k + 1]:
        k += 1
    return ys[k] + (ys[k + 1] - ys[k]) * (x - xs[k]) / (xs[k + 1] - xs[k])


T_ROOM = 295.0
TW = tungsten()
R_ROOM = interp([t for t, _, _ in TW], [r for _, r, _ in TW], T_ROOM)          # R' at 295 K
RATIO = [r / R_ROOM for _, r, _ in TW]                                          # R'(T)/R'(295 K)
assert f"{R_ROOM:.3f}" == "7.026"

# The simulated sample record: the cold measurement (volts across 220 ohm, millivolts across the bulb) and six
# settings (cells, series resistor in ohm, volts across the bulb, volts across the resistor).
COLD = (1.543, 4.87)
R_COLD = COLD[1] * 1e-3 * 220 / COLD[0]
LAB = [(1, 4.7, 0.806, 0.721), (1, 2.2, 1.110, 0.410), (1, 1.0, 1.316, 0.206),
       (2, 4.7, 1.843, 1.185), (2, 2.2, 2.370, 0.644), (2, 1.0, 2.681, 0.316)]


def lab_rows() -> list[dict]:
    """The analysis of the record: I, R, R/R_cold, T from the table and P for each setting."""
    out = []
    for n, rs, vb, vs in LAB:
        i = vs / rs
        r = vb / i
        q = r / R_COLD
        out.append({"cells": n, "Rs": rs, "Vb": vb, "Vs": vs, "I": i, "R": r, "q": q,
                    "T": interp(RATIO, [t for t, _, _ in TW], q), "P": vb * i})
    return out


def line_fit(xs, ys) -> tuple[float, float, float]:
    """Least squares y = a + b x with equal weights: a, b and the standard error of b."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    s = math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2))
    return a, b, s / math.sqrt(sxx)


LR = lab_rows()
SLOPE = line_fit([math.log(r["T"]) for r in LR], [math.log(r["P"]) for r in LR])
assert f"{R_COLD:.4f}" == "0.6944" and [f"{r['T']:.1f}" for r in LR] == ["1495.6", "1661.3", "1761.2", "1972.3",
                                                                          "2146.2", "2231.5"]
assert f"{SLOPE[1]:.2f}" == "4.78" and f"{SLOPE[2]:.2f}" == "0.02"

# Simulated readings of the phone spectrometer at five wavelengths (nm), in counts, at the settings 4, 5 and 6.
LAMS = [450, 500, 550, 600, 650]
S4 = [65, 201, 474, 911, 983]
S5 = [125, 335, 707, 1231, 1239]
S6 = [118, 295, 595, 1010, 970]


def ratio_fit(hi, lo=S4) -> tuple[float, float, float]:
    """The fit of ln(S_hi/S_lo) against 1/lambda in 1/um: intercept, slope (um) and its standard error."""
    return line_fit([1000 / lam for lam in LAMS], [math.log(a / b) for a, b in zip(hi, lo)])


C2_UM = C2 * 1e6                # um K
T4_SPEC = 1 / (1 / LR[5]["T"] + ratio_fit(S6)[1] / C2_UM)
assert f"{ratio_fit(S6)[1]:.4f}" == "0.8836" and f"{T4_SPEC:.0f}" == "1963"


def camera_response(lam_nm: float) -> float:
    """The model of the response of a phone camera of Chapter 1 (fig:cri-lab-spectra), for simulated spectra."""
    return 1 / (1 + math.exp(-(lam_nm - 415) / 9)) / (1 + math.exp((lam_nm - 655) / 9))
