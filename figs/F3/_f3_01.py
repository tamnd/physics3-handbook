"""F3, Chapter 1: the shared numbers and drawings of the figures of Vectors and complex numbers.

The ring of the opening (fig:vec-opening) and of ex:vec-third-rope has two pulls, 40 N at 0 degrees and 30 N at 120
degrees; the third pull cancels their sum. In these figures the three pulls keep the series colours 1, 2 and 3, and a
sum of vectors is drawn in the accent in the figures that use no series colour. The orbit of the Earth comes from
data/F3/horizons-earth (JPL Horizons, the Earth from the Sun, ecliptic of J2000, one row a day in 2025).
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from phb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
EARTH = os.path.join(HERE, "..", "..", "data", "F3", "horizons-earth", "extract", "earth.csv")

G = 9.81  # m/s^2, \const{g} of the book

F1 = np.array([40.0, 0.0])
F2 = 30.0 * np.array([math.cos(math.radians(120)), math.sin(math.radians(120))])
F3 = -(F1 + F2)
assert abs(np.hypot(*F3) - 36.06) < 0.01 and abs(math.degrees(math.atan2(F3[1], F3[0])) % 360 - 226.1) < 0.05
PULLS = ("series1", "series2", "series3")       # the colours of F1, F2 and F3
BODY = tint("ink", 0.86)                        # the light grey fill of a ring, a box or a phone


def pol(r: float, deg: float) -> np.ndarray:
    """The vector of length r at the angle deg (degrees) from the x axis."""
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


def ring(c, p=(0, 0), r=0.12):
    """A metal ring seen from the front: a thick circle."""
    c.circle(p, r, color="ink", width=1.6)


def earth():
    """The rows of earth.csv: (dates, r in km as n x 3, v in km/s as n x 3)."""
    with open(EARTH, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    dates = [w["date_tdb"] for w in rows]
    r = np.array([[float(w["x_km"]), float(w["y_km"]), float(w["z_km"])] for w in rows])
    v = np.array([[float(w["vx_km_s"]), float(w["vy_km_s"]), float(w["vz_km_s"])] for w in rows])
    return dates, r, v


def into_page(c, p, r=0.09, color="ink"):
    """The mark of an arrow into the page: a small circle with a cross."""
    p = np.asarray(p, float)
    c.circle(p, r, color=color, width=0.6)
    k = r / math.sqrt(2)
    c.segment(p + (-k, -k), p + (k, k), color=color, width=0.6)
    c.segment(p + (-k, k), p + (k, -k), color=color, width=0.6)


def out_of_page(c, p, r=0.09, color="ink"):
    """The mark of an arrow out of the page: a small circle with a dot."""
    c.circle(p, r, color=color, width=0.6)
    c.point(p, color=color, r=1.1)


def cross_mark(c, p, k=0.05, color="muted"):
    """A small cross: one line of a field into the page."""
    p = np.asarray(p, float)
    c.segment(p + (-k, -k), p + (k, k), color=color, width=0.5)
    c.segment(p + (-k, k), p + (k, -k), color=color, width=0.5)


def slab(c, p, d, length, thick, fill=None):
    """A thin rectangle (a phone, a handle) from the point p along the direction d, centred across it."""
    p, d = np.asarray(p, float), np.asarray(d, float) / np.linalg.norm(d)
    n = np.array([-d[1], d[0]]) * thick / 2
    q = p + length * d
    c.polygon([p - n, q - n, q + n, p + n], fill=fill if fill is not None else BODY)
