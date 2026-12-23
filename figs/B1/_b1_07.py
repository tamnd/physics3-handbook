"""B1, Chapter 7: the models that the figures of the chapter share.

The air: the isothermal atmosphere p = p0 exp(-z / H) with H = R T / (M g) at T = 288.15 K (eq:bol-isothermal), and
the US Standard Atmosphere 1976 below 11 km, p = p0 (1 - L h / T0)^(g M / (R L)) with L = 6.5 K/km and the
geopotential height h = r0 z / (r0 + z), r0 = 6356.766 km (eq:bol-standard). The constants are those of the standard.

Water: the saturation curve from 0.01 °C to 150 °C in data/B1/water-properties (NIST WebBook, IAPWS-95), with the
pressure, the densities and the enthalpies of the liquid and the vapour. The boiling point at a pressure p is found by
linear interpolation of the temperature in ln p between two rows. The latent heat is L_v = h_v - h_l.

The Clausius-Clapeyron equation with a constant L_v (eq:bol-cc): ln(p / p1) = -(L_v M_w / R)(1 / T - 1 / T1), from
the boiling point T1 = 99.97 °C at p1 = 101.325 kPa, with L_v = 2256 kJ/kg, the value of the data at 100 °C.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "B1", "water-properties", "extract", "water-saturation.csv")

R = 8.314462618        # J/(mol K)
G = 9.80665            # m/s^2, standard gravity
M_AIR = 0.0289644      # kg/mol, the standard
M_W = 0.01801528       # kg/mol, water
P0 = 101.325           # kPa
T0 = 288.15            # K
LAPSE = 0.0065         # K/m
R_EARTH = 6356766.0    # m, the radius of the standard
H = R * T0 / (M_AIR * G)
EXPONENT = G * M_AIR / (R * LAPSE)
assert round(H) == 8435 and round(EXPONENT, 4) == 5.2558


def isothermal(z: float, h: float = H) -> float:
    """The pressure in kPa at the height z in m of the isothermal atmosphere."""
    return P0 * math.exp(-z / h)


def standard(z: float) -> float:
    """The pressure in kPa of the US Standard Atmosphere 1976 at the height z in m (below 11 km)."""
    hg = R_EARTH * z / (R_EARTH + z)
    return P0 * (1 - LAPSE * hg / T0) ** EXPONENT


def table() -> list[dict]:
    with open(DATA, newline="", encoding="utf-8") as fh:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(ln for ln in fh if not ln.startswith("#"))]


SAT = table()
T_C = [r["T_C"] for r in SAT]
P_KPA = [r["p_kPa"] for r in SAT]
L_V = [r["h_v_kJ_kg"] - r["h_l_kJ_kg"] for r in SAT]
assert len(SAT) == 241


def boiling_point(p_kpa: float) -> float:
    """The boiling point in °C at p_kpa, from the data, linear in ln p between two rows."""
    for i in range(len(SAT) - 1):
        if P_KPA[i] <= p_kpa <= P_KPA[i + 1]:
            f = math.log(p_kpa / P_KPA[i]) / math.log(P_KPA[i + 1] / P_KPA[i])
            return T_C[i] + f * (T_C[i + 1] - T_C[i])
    raise ValueError(p_kpa)


def saturation(t_c: float) -> float:
    """The saturation vapour pressure in kPa at t_c, from the data, ln p linear between two rows."""
    for i in range(len(SAT) - 1):
        if T_C[i] <= t_c <= T_C[i + 1]:
            f = (t_c - T_C[i]) / (T_C[i + 1] - T_C[i])
            return P_KPA[i] * (P_KPA[i + 1] / P_KPA[i]) ** f
    raise ValueError(t_c)


def latent(t_c: float) -> float:
    """L_v in kJ/kg at t_c, from the data, linear between two rows."""
    for i in range(len(SAT) - 1):
        if T_C[i] <= t_c <= T_C[i + 1]:
            f = (t_c - T_C[i]) / (T_C[i + 1] - T_C[i])
            return L_V[i] + f * (L_V[i + 1] - L_V[i])
    raise ValueError(t_c)


TB0 = 99.97                      # °C, the boiling point of the data at 101.325 kPa, rounded
LV0 = 2256.0                     # kJ/kg, the data at 100 °C (T1, Chapter 4)
assert round(boiling_point(P0), 2) == TB0 and round(latent(100.0)) == LV0


def cc_boiling_point(p_kpa: float, lv: float = LV0, t1: float = TB0, p1: float = P0) -> float:
    """The boiling point in °C at p_kpa from the Clausius-Clapeyron equation with a constant L_v in kJ/kg."""
    inv = 1 / (t1 + 273.15) - R / (lv * 1000 * M_W) * math.log(p_kpa / p1)
    return 1 / inv - 273.15


def cc_pressure(t_c: float, lv: float = LV0, t1: float = TB0, p1: float = P0) -> float:
    """The saturation pressure in kPa at t_c from the Clausius-Clapeyron equation with a constant L_v."""
    return p1 * math.exp(-lv * 1000 * M_W / R * (1 / (t_c + 273.15) - 1 / (t1 + 273.15)))


# The places of the chapter: height in m.
PLACES = (("Hanoi", 10.0), ("Đà Lạt", 1500.0), ("Fansipan", 3143.0), ("Everest", 8849.0))


# Salt water (Section 5). Bodnar's fit of the freezing point depression theta in K against the salt by mass w in
# percent, w = 1.78 theta - 0.0442 theta^2 + 0.000557 theta^3, from 0 to the eutectic at theta = 21.2 K (bodnar1993);
# the ideal model theta = 2 K_f b with K_f = R T_f^2 / L_f (L_f per kilogram) and b the molality of NaCl.
T_F = 273.15                     # K, the freezing point of pure water
L_F = 334e3                      # J/kg, the latent heat of melting of ice
K_F = R * T_F ** 2 / L_F         # K kg/mol, the freezing constant of water
M_NACL = 0.05844                 # kg/mol
THETA_E = 21.2                   # K, the depression at the eutectic
assert round(K_F, 3) == 1.857


def bodnar_w(theta: float) -> float:
    """The salt by mass in percent at which salt water freezes theta K below 0 °C (bodnar1993)."""
    return 1.78 * theta - 0.0442 * theta ** 2 + 0.000557 * theta ** 3


W_E = bodnar_w(THETA_E)          # percent, the salt at the eutectic
assert round(W_E, 1) == 23.2


def bodnar_t(w: float) -> float:
    """The freezing temperature in °C of salt water with w percent salt by mass, by bisection of bodnar_w."""
    lo, hi = 0.0, THETA_E
    for _ in range(60):
        mid = (lo + hi) / 2
        if bodnar_w(mid) < w:
            lo = mid
        else:
            hi = mid
    return -(lo + hi) / 2


def ideal_t(w: float) -> float:
    """The freezing temperature in °C of the ideal model, 2 K_f b, with w percent salt by mass."""
    b = (w / 100) / ((1 - w / 100) * M_NACL)
    return -2 * K_F * b
