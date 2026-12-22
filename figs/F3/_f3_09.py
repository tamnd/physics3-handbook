"""F3, Chapter 9: the shared tools of the figures of Curvilinear coordinates.

- polar(r, p) and the plane unit vectors rhat(p) and phat(p) of eq:crv-polar-unit (angles in degrees);
- sph(r, t, p): the point with the spherical coordinates r, theta and phi of eq:mul-spherical (degrees), and the
  unit vectors of eq:crv-spherical-unit;
- the field of a small magnet, eq:crv-dipole-field, as B_r = 2 cos(theta)/r^3 and B_theta = sin(theta)/r^3 in units of
  mu0 m/(4 pi), and its field lines r = L sin^2(theta) in a plane through the moment;
- globe(c, R, eye, ...): a wire frame of meridians and circles of latitude, the near side solid and the far side
  dashed, for the 3D figures;
- prem(): the PREM profile of data/F3/prem (r in km, the density in kg/m^3 and the mass inside), with the field
  g = G M(r)/r^2 at each row, and G = 6.67430e-11 m^3/(kg s^2) of constants.yaml;
- wmm(t) and wmm_field(...): the coefficients of data/F3/wmm2025 at the decimal year t, and the north, east and down
  parts X, Y and Z of the field (nT) at a geodetic latitude and longitude on the WGS84 ellipsoid, summed to the degree
  nmax by the same sums as fetch.py of the data set, which checks them against the 100 test values of NCEI;
  wmm_pole(t) is the north geomagnetic pole of the dipole terms (n = 1), and magnetic_latitude(...) is the latitude
  from that pole.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from phb.figlib import style

HERE = os.path.dirname(os.path.abspath(__file__))
PREM_CSV = os.path.join(HERE, "..", "..", "data", "F3", "prem", "extract", "prem-profile.csv")
WMM_CSV = os.path.join(HERE, "..", "..", "data", "F3", "wmm2025", "extract", "wmm2025-coefficients.csv")
WMM_A, WGS84_A, WGS84_B, WMM_EPOCH = 6371.2, 6378.137, 6356.7523142, 2025.0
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


def wmm(t: float = 2027.0):
    """The Gauss coefficients g[(n, m)] and h[(n, m)] of data/F3/wmm2025 in nT at the decimal year t."""
    g, h = {}, {}
    with open(WMM_CSV, newline="") as f:
        for row in csv.DictReader(f):
            k = (int(row["n"]), int(row["m"]))
            g[k] = float(row["g_nT"]) + (t - WMM_EPOCH) * float(row["dg_nT_per_yr"])
            h[k] = float(row["h_nT"]) + (t - WMM_EPOCH) * float(row["dh_nT_per_yr"])
    return g, h


def _legendre(nmax: int, theta: float):
    c, s = math.cos(theta), math.sin(theta)
    P = [[0.0] * (nmax + 2) for _ in range(nmax + 2)]
    dP = [[0.0] * (nmax + 2) for _ in range(nmax + 2)]
    P[0][0] = 1.0
    for n in range(1, nmax + 1):
        for m in range(0, n + 1):
            if n == m:
                k = 1.0 if n == 1 else math.sqrt(1 - 1 / (2 * n))
                P[n][n] = k * s * P[n - 1][n - 1]
                dP[n][n] = k * (s * dP[n - 1][n - 1] + c * P[n - 1][n - 1])
            else:
                a = (2 * n - 1) / math.sqrt(n * n - m * m)
                b = math.sqrt(((n - 1) ** 2 - m * m) / (n * n - m * m)) if n > 1 else 0.0
                P[n][m] = a * c * P[n - 1][m] - (b * P[n - 2][m] if n > 1 else 0.0)
                dP[n][m] = a * (c * dP[n - 1][m] - s * P[n - 1][m]) - (b * dP[n - 2][m] if n > 1 else 0.0)
    return P, dP


def wmm_spherical(g, h, r: float, theta: float, lon: float, nmax: int = 12):
    """B_r, B_theta and B_phi (nT) at the geocentric radius r (km), colatitude theta and longitude lon (radians)."""
    P, dP = _legendre(nmax, theta)
    br = bt = bp = 0.0
    for n in range(1, nmax + 1):
        f = (WMM_A / r) ** (n + 2)
        for m in range(0, n + 1):
            gc, hc = g[(n, m)], h[(n, m)]
            cm, sm = math.cos(m * lon), math.sin(m * lon)
            br += (n + 1) * f * (gc * cm + hc * sm) * P[n][m]
            bt -= f * (gc * cm + hc * sm) * dP[n][m]
            bp += f * m * (gc * sm - hc * cm) * P[n][m] / math.sin(theta)
    return br, bt, bp


def wmm_field(g, h, lat: float, lon: float, nmax: int = 12, height: float = 0.0):
    """X (north), Y (east) and Z (down) in nT at a geodetic latitude and longitude (degrees) and a height (km)."""
    la, lo = math.radians(lat), math.radians(lon)
    a2, b2 = WGS84_A ** 2, WGS84_B ** 2
    sl, cl = math.sin(la), math.cos(la)
    rho = math.sqrt(a2 * cl * cl + b2 * sl * sl)
    zz, xx = (height + b2 / rho) * sl, (height + a2 / rho) * cl
    r, theta = math.hypot(xx, zz), math.atan2(xx, zz)
    psi = (math.pi / 2 - theta) - la
    br, bt, bp = wmm_spherical(g, h, r, theta, lo, nmax)
    xc, yc, zc = -bt, bp, -br
    return xc * math.cos(psi) - zc * math.sin(psi), yc, xc * math.sin(psi) + zc * math.cos(psi)


def inclination(x: float, y: float, z: float) -> float:
    return math.degrees(math.atan2(z, math.hypot(x, y)))


def wmm_pole(g, h):
    """The size B0 (nT) of the dipole terms and the latitude and longitude (degrees) of the north geomagnetic pole."""
    b0 = math.sqrt(g[(1, 0)] ** 2 + g[(1, 1)] ** 2 + h[(1, 1)] ** 2)
    return b0, 90 - math.degrees(math.acos(-g[(1, 0)] / b0)), math.degrees(math.atan2(-h[(1, 1)], -g[(1, 1)]))


def magnetic_latitude(g, h, lat: float, lon: float) -> float:
    """The latitude (degrees) of a place measured from the north geomagnetic pole of the dipole terms."""
    _, plat, plon = wmm_pole(g, h)
    la, lo, pa, po = (math.radians(v) for v in (lat, lon, plat, plon))
    return math.degrees(math.asin(math.sin(la) * math.sin(pa) + math.cos(la) * math.cos(pa) * math.cos(lo - po)))
