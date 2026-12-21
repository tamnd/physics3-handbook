"""F3, Chapter 3: the shared numbers of the figures of Integrals.

The rubber band of the opening (fig:itg-opening) and of the lab carries loads of 0 to 1.60 kg in steps of 0.20 kg,
so the force is F = m g with g = 9.81 m/s^2. Its stretch on the way up is BAND_UP (cm); the trapezoid rule on these
readings gives the work 1.7226 J, the "about 1.7 J" of the opening (asserted). On the way down it reads BAND_DOWN, and
the band gives back 1.3597 J; the loop between the curves holds 0.3630 J (asserted). The spring of @ex:itg-spring has
k = 200 N/m and is stretched to 0.10 m. The air of @ex:itg-air-column comes from data/F3/ussa1976 (the U.S. Standard
Atmosphere, 1976, every kilometre from 0 to 86 km).
"""

from __future__ import annotations

import csv
import os

import numpy as np

from phb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
AIR = os.path.join(HERE, "..", "..", "data", "F3", "ussa1976", "extract", "atmosphere.csv")

G = 9.81                                        # m/s^2, \const{g} of the book
K = 200.0                                       # N/m, the spring of ex:itg-spring
X1 = 0.10                                       # m, its stretch

LOADS = np.arange(9) * 0.20                     # kg
BAND_UP = np.array([0.0, 2.4, 6.1, 10.2, 14.0, 17.3, 20.0, 22.2, 24.0])      # cm, loading
BAND_DOWN = np.array([1.0, 5.0, 9.4, 13.6, 17.0, 19.8, 22.0, 23.4, 24.0])    # cm, unloading, at the same loads
FORCE = LOADS * G                               # N
BODY = tint("ink", 0.86)                        # the light grey fill of a body


def trapezoid(xs, ys) -> float:
    """The trapezoid rule on readings at any steps."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    return float(np.sum((xs[1:] - xs[:-1]) * (ys[1:] + ys[:-1]) / 2))


W_IN = trapezoid(BAND_UP / 100, FORCE)
W_OUT = trapezoid(BAND_DOWN / 100, FORCE)       # the work the band gives back on the way down
assert abs(W_IN - 1.7226) < 5e-5 and abs(W_OUT - 1.3597) < 5e-5 and abs(W_IN - W_OUT - 0.3630) < 5e-5


def air():
    """The columns of atmosphere.csv: z in km, and the density in kg/m^3."""
    with open(AIR, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    z = np.array([float(w["z_km"]) for w in rows])
    rho = np.array([float(w["rho_kg_m3"]) for w in rows])
    return z, rho


def simpson(f, a: float, b: float, n: int) -> float:
    """Simpson's rule with n strips (n even)."""
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return float((b - a) / n / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()))


def midpoint(f, a: float, b: float, n: int) -> float:
    h = (b - a) / n
    return float(h * f(a + h * (np.arange(n) + 0.5)).sum())


def trap(f, a: float, b: float, n: int) -> float:
    x = np.linspace(a, b, n + 1)
    return trapezoid(x, f(x))
