"""B1, Chapter 6: the models that the figures of the chapter share.

Water: the density, the heat capacity and the conductivity at 20 °C and 60 °C, from data/B1/water-properties (NIST
WebBook, IAPWS-95), and the diffusivity D = lambda / (rho c_p).

The slab: a slab of thickness L, at T0 everywhere at t = 0, with both faces held at Ts from t = 0. With x from the
centre and theta = (T - Ts) / (T0 - Ts),
    theta = sum_{k >= 0} 4 (-1)^k / ((2k + 1) pi) cos((2k + 1) pi x / L) exp(-(2k + 1)^2 pi^2 D t / L^2),
and the first term at the centre gives the time t = L^2 / (pi^2 D) ln((4 / pi) / theta_c) (sec:cok-diffusion).

The half space: a body at T0 whose face is held at Ts from t = 0: theta = erf(x / (2 sqrt(D t))).

The egg: a uniform sphere of radius R, at T0 at t = 0, with its surface held at Tw from t = 0. With
theta = (T - Tw) / (T0 - Tw) and tau = R^2 / (pi^2 D),
    theta(r, t) = sum_{n >= 1} 2 (-1)^(n + 1) (R / (n pi r)) sin(n pi r / R) exp(-n^2 t / tau),
and at the centre the factor R sin(n pi r / R) / (n pi r) is 1 (eq:cok-sphere-series). The radius is that of a sphere
of water of the same mass, rho = 1000 kg/m^3, and D = 1.5e-7 m^2/s; both are model values (sec:cok-egg). The yolk is
17 g of the 50 g of a large egg (USDA SR Legacy), so its edge is at r = 0.34^(1/3) R = 0.70 R.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "B1")


def table(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    return rows


WATER = {float(r["T_C"]): (float(r["rho_kg_m3"]), 1000 * float(r["cp_J_gK"]), float(r["k_W_mK"]))
         for r in table(os.path.join(DATA, "water-properties", "extract", "water-isobar.csv"))}
BOIL = [(float(r["T_C"]), float(r["p_kPa"]))
        for r in table(os.path.join(DATA, "water-properties", "extract", "water-boiling.csv"))]


def diffusivity(t_c: float) -> float:
    rho, cp, lam = WATER[t_c]
    return lam / (rho * cp)


D_EGG = 1.5e-7          # m^2/s, a model value
RHO_EGG = 1000.0        # kg/m^3, a model value
YOLK = 0.34 ** (1 / 3)  # r/R at the edge of the yolk
D_MEAT = 1.4e-7         # m^2/s, a model value for a steak, near water at 20 °C
assert abs(diffusivity(20.0) - 1.432e-7) < 1e-10 and abs(diffusivity(60.0) - 1.582e-7) < 1e-10
assert round(YOLK, 2) == 0.70


def radius(m_g: float) -> float:
    """The radius in m of a sphere of water of mass m_g grams."""
    return (3 * m_g / 1000 / (4 * math.pi * RHO_EGG)) ** (1 / 3)


def tau(m_g: float, d: float = D_EGG) -> float:
    return radius(m_g) ** 2 / (math.pi ** 2 * d)


def sphere(rf: float, s: float, n: int = 200) -> float:
    """theta at r = rf R and t = s tau, from the series; rf = 0 is the centre."""
    tot = 0.0
    for k in range(1, n + 1):
        f = 1.0 if rf < 1e-9 else math.sin(k * math.pi * rf) / (k * math.pi * rf)
        tot += 2 * (-1) ** (k + 1) * f * math.exp(-k * k * s)
    return tot


def sphere_time(rf: float, theta: float) -> float:
    """The time t / tau at which theta at r = rf R falls to theta, from the full series, by bisection."""
    lo, hi = 1e-4, 20.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if sphere(rf, mid) > theta:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def first_term_time(theta: float) -> float:
    """t / tau at the centre of a sphere from the first term, theta = 2 exp(-t / tau) (eq:cok-egg-time)."""
    return math.log(2 / theta)


def slab(xf: float, s: float, n: int = 200) -> float:
    """theta in a slab at x = xf L from the centre (|xf| <= 1/2) and t = s L^2 / D."""
    tot = 0.0
    for k in range(n):
        j = 2 * k + 1
        tot += 4 * (-1) ** k / (j * math.pi) * math.cos(j * math.pi * xf) * math.exp(-j * j * math.pi ** 2 * s)
    return tot


def boiling_point(p_kpa: float) -> float:
    """The boiling point in °C at the pressure p_kpa, by linear interpolation in the WebBook saturation curve."""
    for (t0, p0), (t1, p1) in zip(BOIL, BOIL[1:]):
        if p0 <= p_kpa <= p1:
            return t0 + (t1 - t0) * (p_kpa - p0) / (p1 - p0)
    raise ValueError(p_kpa)


def pressure(z_m: float) -> float:
    """The pressure in kPa of the US Standard Atmosphere 1976 at the geometric height z_m (below 11 km)."""
    h = 6356766 * z_m / (6356766 + z_m)
    return 101.325 * (1 - 0.0065 * h / 288.15) ** (9.80665 * 0.0289644 / (8.31432 * 0.0065))
