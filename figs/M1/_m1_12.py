"""M1, Chapter 12: the helpers of the figures of the chapter Orbits.

The constants are those of constants.yaml (IAU 2015 nominal values and the IAU 2012 astronomical unit) and of the
IAU 2009 system (the mass ratio of the Moon to the Earth). The data of the chapter are in _m1_12_data.py, which
_m1_12_fetch.py writes from JPL Horizons, the JPL Small-Body Database and CelesTrak.
"""

from __future__ import annotations

import math

import numpy as np

GM_SUN = 1.3271244e20          # m^3/s^2, IAU 2015 B3, nominal
GM_E = 3.986004e14             # m^3/s^2, IAU 2015 B3, nominal
R_E = 6.3781e6                 # m, IAU 2015 B3, nominal equatorial radius
R_SUN = 6.957e8                # m, IAU 2015 B3, nominal
AU = 149597870700.0            # m, IAU 2012 B2, exact
MU_MOON = 0.0123000371         # mass of the Moon / mass of the Earth, IAU 2009
DAY = 86400.0                  # s
K_GAUSS = 0.01720209895        # au^(3/2) / day, the Gaussian constant: GM_sun = k^2 au^3/day^2

# The mass of each planetary system (with its moons) as a fraction of the mass of the Sun (IAU 2009, DE440).
MASS_RATIO = {"Mercury": 1 / 6023597.4, "Venus": 1 / 408523.72, "Earth": 1 / 328900.56, "Mars": 1 / 3098703.6,
              "Jupiter": 1 / 1047.3486, "Saturn": 1 / 3497.898, "Uranus": 1 / 22902.98, "Neptune": 1 / 19412.24}


def conic(p: float, e: float, th0: float | None = None, th1: float | None = None, n: int = 361, rmax: float = 1e9,
          w: float = 0.0) -> np.ndarray:
    """The points of r = p / (1 + e cos theta) with the focus at the origin and the periapsis along the angle w.
    For e >= 1 the angles stop where r passes rmax."""
    if th0 is None:
        if e < 1:
            th0, th1 = -math.pi, math.pi
        else:
            lim = math.acos(-1 / e) if e > 1 else math.pi
            lim = min(lim - 1e-3, math.acos(max(-1.0, min(1.0, (p / rmax - 1) / e))) if e > 0 else lim)
            th0, th1 = -lim, lim
    th = np.linspace(th0, th1, n)
    r = p / (1 + e * np.cos(th))
    return np.column_stack([r * np.cos(th + w), r * np.sin(th + w)])


def ellipse(a: float, e: float, n: int = 361, w: float = 0.0) -> np.ndarray:
    """The ellipse of semi-major axis a and eccentricity e with one focus at the origin."""
    return conic(a * (1 - e * e), e, n=n, w=w)


def eccentric_anomaly(M: float, e: float) -> float:
    """The solution E of Kepler's equation E - e sin E = M, by Newton's method."""
    E = M if e < 0.8 else math.pi
    for _ in range(50):
        d = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= d
        if abs(d) < 1e-14:
            break
    return E


def position(a: float, e: float, frac: float) -> np.ndarray:
    """The position on the ellipse (focus at the origin, periapsis on +x) at the fraction `frac` of the period
    after the periapsis."""
    E = eccentric_anomaly(2 * math.pi * frac, e)
    return np.array([a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)])


def launch(k: float) -> tuple[float, float]:
    """The orbit of a body launched at right angles to the radius at r0 = 1 with the speed k v_c: the semi-major axis
    a = 1 / (2 - k^2) and the eccentricity e = |k^2 - 1| (the specimen on the site uses the same formulas)."""
    return 1 / (2 - k * k), abs(k * k - 1)


def hohmann(r1: float, r2: float, gm: float = 1.0) -> tuple[float, float, float]:
    """The two kicks and the time of flight of the Hohmann transfer from the circle r1 to the circle r2."""
    at = (r1 + r2) / 2
    d1 = math.sqrt(gm / r1) * (math.sqrt(2 * r2 / (r1 + r2)) - 1)
    d2 = math.sqrt(gm / r2) * (1 - math.sqrt(2 * r1 / (r1 + r2)))
    return d1, d2, math.pi * math.sqrt(at ** 3 / gm)


def sector(a: float, e: float, f0: float, f1: float, n: int = 60) -> np.ndarray:
    """The region swept by the radius from the focus between the fractions f0 and f1 of the period."""
    pts = [position(a, e, f0 + (f1 - f0) * i / (n - 1)) for i in range(n)]
    return np.array([[0.0, 0.0]] + [list(p) for p in pts])
