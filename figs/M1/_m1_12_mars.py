"""The data set horizons-mars for the figure m1-12-mars-fit and the lab lab:mars-orbit of M1 chapter 12: the positions
of Mars from JPL Horizons and the least-squares fit of the orbit to them."""

from __future__ import annotations

import csv
import math
import os

import numpy as np

MARS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "horizons-mars", "extract",
                         "mars.csv")


def mars() -> tuple[np.ndarray, np.ndarray]:
    """The data set horizons-mars: the Julian dates (TDB) and the positions x, y, z of Mars in au, from the centre of
    the Sun in the ecliptic frame of J2000, every 5 days from 2019-01-01 to 2025-01-01 (JPL Horizons, DE441)."""
    with open(MARS_FILE) as f:
        rows = list(csv.DictReader(f))
    t = np.array([float(r["jd_tdb"]) for r in rows])
    x = np.array([[float(r[k]) for k in ("x_au", "y_au", "z_au")] for r in rows])
    return t, x


def fit_orbit(r: np.ndarray, th: np.ndarray) -> tuple[np.ndarray, float, float, float, float]:
    """The least-squares fit 1/r = C0 + C1 cos th + C2 sin th of the lab lab:mars-orbit: the coefficients, p, e, the
    angle of the perihelion w (degrees, 0 to 360) and a = p / (1 - e^2)."""
    m = np.column_stack([np.ones_like(th), np.cos(th), np.sin(th)])
    c = np.linalg.lstsq(m, 1 / r, rcond=None)[0]
    p = 1 / c[0]
    e = p * math.hypot(c[1], c[2])
    return c, p, e, math.degrees(math.atan2(c[2], c[1])) % 360, p / (1 - e * e)
