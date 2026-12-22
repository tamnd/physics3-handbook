"""F3, Chapter 9: the shared tools of the figures of Curvilinear coordinates.

- polar(r, p) and the plane unit vectors rhat(p) and phat(p) of eq:crv-polar-unit (angles in degrees);
- sph(r, t, p): the point with the spherical coordinates r, theta and phi of eq:mul-spherical (degrees), and the
  unit vectors of eq:crv-spherical-unit;
- the field of a small magnet, eq:crv-dipole-field, as B_r = 2 cos(theta)/r^3 and B_theta = sin(theta)/r^3 in units of
  mu0 m/(4 pi), and its field lines r = L sin^2(theta) in a plane through the moment;
- globe(c, R, eye, ...): a wire frame of meridians and circles of latitude, the near side solid and the far side
  dashed, for the 3D figures;
- prem(): the PREM profile of data/F3/prem (r in km, the density in kg/m^3 and the mass inside), with the field
  g = G M(r)/r^2 at each row, and G = 6.67430e-11 m^3/(kg s^2) of constants.yaml.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from phb.figlib import style

HERE = os.path.dirname(os.path.abspath(__file__))
PREM_CSV = os.path.join(HERE, "..", "..", "data", "F3", "prem", "extract", "prem-profile.csv")
G = 6.67430e-11


def polar(r: float, p: float) -> np.ndarray:
    a = math.radians(p)
    return np.array([r * math.cos(a), r * math.sin(a)])


def rhat(p: float) -> np.ndarray:
    a = math.radians(p)
    return np.array([math.cos(a), math.sin(a)])


def phat(p: float) -> np.ndarray:
    a = math.radians(p)
    return np.array([-math.sin(a), math.cos(a)])


def sph(r: float, t: float, p: float) -> np.ndarray:
    t, p = math.radians(t), math.radians(p)
    return np.array([r * math.sin(t) * math.cos(p), r * math.sin(t) * math.sin(p), r * math.cos(t)])


def sph_units(t: float, p: float):
    """The unit vectors r, theta and phi of eq:crv-spherical-unit at the angles t and p (degrees)."""
    t, p = math.radians(t), math.radians(p)
    r = np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])
    th = np.array([math.cos(t) * math.cos(p), math.cos(t) * math.sin(p), -math.sin(t)])
    ph = np.array([-math.sin(p), math.cos(p), 0.0])
    return r, th, ph


def dipole(r: float, t: float) -> tuple[float, float]:
    """B_r and B_theta of eq:crv-dipole-field in units of mu0 m/(4 pi), with the moment along +z (t in degrees)."""
    a = math.radians(t)
    return 2 * math.cos(a) / r ** 3, math.sin(a) / r ** 3


def dipole_line(L: float, r_min: float = 0.0, n: int = 241) -> np.ndarray:
    """The field line r = L sin^2(theta) in the half plane x > 0 of a plane through the moment, as (x, z) points,
    kept where r >= r_min."""
    t = np.linspace(1e-3, math.pi - 1e-3, n)
    r = L * np.sin(t) ** 2
    pts = np.stack([r * np.sin(t), r * np.cos(t)], 1)
    return pts[r >= r_min]


def globe(c, R: float, eye: np.ndarray, lats=(-60, -30, 0, 30, 60), lons=range(0, 360, 30), color="muted",
          width=style.CONSTR, back=False):
    """Circles of latitude (degrees north) and meridians (degrees east) on a sphere of radius R, the near side solid;
    the far side is dashed in light grey when back is True."""
    def wire(pts):
        for p, q in zip(pts[:-1], pts[1:]):
            if (p + q) @ eye > 0:
                c.segment3(p, q, color=color, width=width)
            elif back:
                c.path([p, q], color="light", width=width, dash="dashed", layer=0)
    for lat in lats:
        wire([sph(R, 90 - lat, p) for p in np.linspace(0, 360, 145)])
    for lon in lons:
        wire([sph(R, t, lon) for t in np.linspace(0, 180, 73)])


def eye_vector(az: float, el: float) -> np.ndarray:
    a, e = math.radians(az), math.radians(el)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def prem():
    """r (km), the density (kg/m^3) and g (m/s^2) of PREM, in the order of the file: a radius where the density
    jumps comes twice, first with the value below the jump, so that a line through the rows draws the jump."""
    rs, rho, g = [], [], []
    with open(PREM_CSV, newline="") as f:
        for row in csv.DictReader(f):
            r = float(row["r_km"])
            m = float(row["mass_inside_kg"])
            rs.append(r)
            rho.append(float(row["density_kg_m3"]))
            g.append(G * m / (r * 1e3) ** 2 if r > 0 else 0.0)
    return np.array(rs), np.array(rho), np.array(g)
