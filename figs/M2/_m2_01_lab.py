"""M2, Chapter 1: the simulated readings of lab:sho-phone-spring and lab:sho-band, which the lab figures share.

These are simulated readings, not a measurement. A real run of the lab should replace them (issue #393 asks
for one). They were computed once and rounded as a reader would write them down, and the
tables of 06-sho-phone-spring.md print the same numbers.

The spring: k = 24.0 N/m and a mass of 45 g, so m_eff = 15 g (der:sho-spring-mass). The hanging mass m is the phone,
the bag and the clip (205 g) with 0 to 250 g of water, weighed to 1 g. Each period has a random error of 2 ms, and
each stretch a random error of 1 mm. The fit of T^2 against m (least squares, equal weights) gives the slope
1.636 s^2/kg and the intercept 0.0275 s^2, so k = 24.13 N/m and m_eff = 16.8 g (asserts below).

The band: the force F = 15 x + 400 x^3 (N, with x in m), which stiffens as it stretches. Its period at each load is
2 pi sqrt(m/k_local), with the local stiffness k_local = dF/dx = 15 + 1200 x^2; the mass of the band is left out.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import physics as ph

G = 9.81                      # m/s^2, \const{g} of the book
K_TRUE, MS = 24.0, 0.045      # N/m and kg, the spring of the simulated run
SIG_T = 0.002                 # s, the random error of each period

M = np.array([0.205, 0.255, 0.306, 0.355, 0.404, 0.455])     # kg, the hanging mass
T = np.array([0.603, 0.665, 0.726, 0.781, 0.833, 0.876])     # s, the period from phyphox
X = np.array([8.4, 10.4, 12.6, 14.5, 16.6, 18.4])            # cm, the stretch at rest

BAND_X = np.array([10.3, 12.1, 13.3, 14.8, 15.7, 17.0])      # cm, the stretch of the band at rest
BAND_T = np.array([0.538, 0.557, 0.573, 0.587, 0.592, 0.605])  # s, the period on the band
SIG_T2 = 2 * T * SIG_T                                       # s^2, the error bar of each T^2


def band_force(x):
    """The force (N) of the model band at the stretch x (m)."""
    return 15 * x + 400 * x ** 3


FIT = ph.linear_fit(M, T ** 2)
SLOPE, INTER, S_SLOPE, S_INTER = FIT.slope, FIT.intercept, FIT.slope_err, FIT.intercept_err
RES = T ** 2 - FIT(M)
K_FIT = 4 * math.pi ** 2 / SLOPE
MEFF_FIT = INTER / SLOPE
STATIC_SLOPE = ph.linear_fit(M, X / 100).slope          # m/kg, g/k

assert abs(SLOPE - 1.636) < 5e-4 and abs(S_SLOPE - 0.019) < 5e-4
assert abs(INTER - 0.0275) < 5e-5 and abs(S_INTER - 0.0063) < 5e-5
assert abs(K_FIT - 24.13) < 5e-3 and abs(MEFF_FIT - 0.0168) < 5e-5
assert abs(STATIC_SLOPE - 0.404) < 5e-4 and abs(G / STATIC_SLOPE - 24.3) < 0.05
assert abs(RES).max() < 0.0055                # s^2, within about twice the error of T^2
# the band: each printed stretch and period is within its random error of the model
for m, x, t in zip(M, BAND_X, BAND_T):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if band_force(mid) < m * G else (lo, mid)
    assert abs(100 * lo - x) < 0.35
    assert abs(2 * math.pi * math.sqrt(m / (15 + 1200 * lo ** 2)) - t) < 0.007
