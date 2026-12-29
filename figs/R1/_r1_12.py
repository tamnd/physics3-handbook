"""R1, Chapter 12: the numbers that the figures of the chapter share.

- The rocket of constant proper acceleration g = 9.81 m/s^2: c/g = 0.9684 year and c^2/g = 0.9684 light year. From
  rest at the Earth at t = 0 its world line is X^2 - c^2 t^2 = (c^2/g)^2 with X = x + c^2/g (eq:eqv-hyperbola), and
  after the time tau of its clock x = (c^2/g)(cosh(g tau/c) - 1), ct = (c^2/g) sinh(g tau/c) (eq:lrt-rocket).
- A flash sent from the Earth at t_e < c/g reaches the rocket at t = t_e (2a - t_e) / (2 (a - t_e)), a = c/g
  (exr:eqv-late-message): 0.767 year for t_e = 0.5 year, at x = 0.267 light year.
- A clock in a circular orbit of radius r gains (GM/c^2)(1/R - 3/(2r)) on a clock on the ground (eq:eqv-orbit),
  with R = 6371 km and GM = 3.986004418e14 m^3/s^2: +45.72 and -7.21 us a day for GPS, 38.51 in all, and zero at
  the height R/2 = 3185.5 km.
"""

import math

C = 2.99792458e8           # m/s
G = 9.81                   # m/s^2
YEAR = 3.15576e7           # s, the Julian year
DAY = 86400.0              # s
CG = C / G / YEAR          # c/g in years, and c^2/g in light years
GM = 3.986004418e14        # m^3/s^2
R_E = 6.371e6              # m
GMC2 = GM / C ** 2         # m

assert round(CG, 4) == 0.9684


def rocket_x(tau: float) -> float:
    """The distance of the rocket from the Earth in light years after tau years of its clock."""
    return CG * (math.cosh(tau / CG) - 1)


def rocket_t(tau: float) -> float:
    """The time of the Earth in years after tau years of the clock of the rocket."""
    return CG * math.sinh(tau / CG)


def arrival(te: float) -> float:
    """The time of the Earth at which a flash sent from the Earth at te reaches the rocket, in years."""
    return te * (2 * CG - te) / (2 * (CG - te))


T05 = arrival(0.5)
assert round(T05, 3) == 0.767 and round(T05 - 0.5, 3) == 0.267
assert abs((T05 - 0.5 + CG) ** 2 - T05 ** 2 - CG ** 2) < 1e-12


def height_gain(h_km: float) -> float:
    """The gain of a clock at rest at the height h over the ground, from the height alone, in us a day."""
    r = R_E + h_km * 1e3
    return GMC2 * (1 / R_E - 1 / r) * DAY * 1e6


def speed_loss(h_km: float) -> float:
    """The loss of a clock in a circular orbit at the height h, from its speed, in us a day (a negative number)."""
    r = R_E + h_km * 1e3
    return -GMC2 / (2 * r) * DAY * 1e6


def orbit_gain(h_km: float) -> float:
    return height_gain(h_km) + speed_loss(h_km)


H_GPS = 26561.75 - 6371.0
H_GEO = 42164.0 - 6371.0
H_ISS = 420.0
H_ZERO = R_E / 2e3
assert round(height_gain(H_GPS), 2) == 45.72 and round(speed_loss(H_GPS), 2) == -7.21
assert round(orbit_gain(H_GPS), 2) == 38.51 and abs(orbit_gain(H_ZERO)) < 1e-12
assert round(orbit_gain(H_GEO), 1) == 46.5 and round(orbit_gain(H_ISS), 1) == -24.5
