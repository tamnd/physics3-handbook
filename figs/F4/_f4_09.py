"""Shared numbers of F4, Chapter 9: Legendre polynomials, the Schmidt functions and the IGRF-14 field.

legendre(l, x)       the Legendre polynomial P_l(x), by the recurrence (l + 1) P_{l+1} = (2l + 1) x P_l - l P_{l-1}.
schmidt(nmax, th)    the Schmidt semi-normalised functions P_n^m(cos th) and their derivatives in th, as arrays.
coefficients(epoch)  the Gauss coefficients g[(n, m)] and h[(n, m)] of IGRF-14 in nT, from
                     data/F4/igrf14/extract/igrf14-coefficients.csv; the epoch is a column name such as "2025.0".
field(g, h, th, ph)  the parts B_r, B_theta, B_phi in nT on the sphere of the reference radius (r = a), at the
                     colatitude th and the east longitude ph in radians, to the largest degree nmax.
at_epoch(t)          the coefficients g, h at the decimal year t from 2025.0 to 2030.0, with the rates of change (sv).
at_place(g, h, lat, lon, height)  the parts X (north), Y (east), Z (down) in nT at a geodetic latitude and east
                     longitude in degrees and a height in km above the WGS84 ellipsoid, to degree 13.

field() is that of the reference sphere of radius 6371.2 km, not of the ellipsoid; at the ground it differs from the
field of the WGS84 ellipsoid by under 1 %, which the maps of the chapter do not show. at_place() is the field on the
ellipsoid, for the lab.
"""

import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "..", "..", "data", "F4", "igrf14", "extract", "igrf14-coefficients.csv")
A_REF = 6371.2              # the reference radius of the IGRF, km


def legendre(l, x):
    x = np.asarray(x, dtype=float)
    p0, p1 = np.ones_like(x), x
    if l == 0:
        return p0
    for k in range(1, l):
        p0, p1 = p1, ((2 * k + 1) * x * p1 - k * p0) / (k + 1)
    return p1


def schmidt(nmax, th):
    """P[n][m] and dP[n][m] (derivative in th) for 0 <= m <= n <= nmax, each an array like th."""
    th = np.asarray(th, dtype=float)
    c, s = np.cos(th), np.sin(th)
    z = np.zeros_like(th)
    P = [[z.copy() for _ in range(nmax + 2)] for _ in range(nmax + 2)]
    dP = [[z.copy() for _ in range(nmax + 2)] for _ in range(nmax + 2)]
    P[0][0] = np.ones_like(th)
    for n in range(1, nmax + 1):
        for m in range(0, n + 1):
            if n == m:
                k = 1.0 if n == 1 else np.sqrt(1 - 1 / (2 * n))
                P[n][n] = k * s * P[n - 1][n - 1]
                dP[n][n] = k * (s * dP[n - 1][n - 1] + c * P[n - 1][n - 1])
            else:
                a = (2 * n - 1) / np.sqrt(n * n - m * m)
                b = np.sqrt(((n - 1) ** 2 - m * m) / (n * n - m * m)) if n > 1 else 0.0
                P[n][m] = a * c * P[n - 1][m] - (b * P[n - 2][m] if n > 1 else 0.0)
                dP[n][m] = a * (c * dP[n - 1][m] - s * P[n - 1][m]) - (b * dP[n - 2][m] if n > 1 else 0.0)
    return P, dP


def coefficients(epoch="2025.0"):
    g, h = {}, {}
    with open(TABLE, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            n, m = int(row["n"]), int(row["m"])
            (g if row["kind"] == "g" else h)[(n, m)] = float(row[epoch])
    for (n, m) in g:
        h.setdefault((n, m), 0.0)
    return g, h


def field(g, h, th, ph, nmax=13):
    th, ph = np.broadcast_arrays(np.asarray(th, dtype=float), np.asarray(ph, dtype=float))
    P, dP = schmidt(nmax, th)
    br, bt, bp = np.zeros_like(th), np.zeros_like(th), np.zeros_like(th)
    s = np.sin(th)
    for n in range(1, nmax + 1):
        for m in range(0, n + 1):
            gc, hc = g.get((n, m), 0.0), h.get((n, m), 0.0)
            cm, sm = np.cos(m * ph), np.sin(m * ph)
            br += (n + 1) * (gc * cm + hc * sm) * P[n][m]
            bt -= (gc * cm + hc * sm) * dP[n][m]
            bp += m * (gc * sm - hc * cm) * P[n][m] / np.where(s == 0, 1e-12, s)
    return br, bt, bp


def strength(g, h, th, ph, nmax=13):
    br, bt, bp = field(g, h, th, ph, nmax)
    return np.sqrt(br ** 2 + bt ** 2 + bp ** 2)


def at_epoch(t):
    g, h = coefficients("2025.0")
    rate = {}
    with open(TABLE, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rate[(row["kind"], int(row["n"]), int(row["m"]))] = float(row["sv"])
    g = {k: v + rate[("g",) + k] * (t - 2025.0) for k, v in g.items()}
    h = {k: v + rate.get(("h",) + k, 0.0) * (t - 2025.0) for k, v in h.items()}
    return g, h


WGS_A, WGS_F = 6378.137, 1 / 298.257223563     # the WGS84 ellipsoid, km


def at_place(g, h, lat, lon, height=0.0, nmax=13):
    phi = np.radians(lat)
    e2 = WGS_F * (2 - WGS_F)
    nu = WGS_A / np.sqrt(1 - e2 * np.sin(phi) ** 2)
    rho, z = (nu + height) * np.cos(phi), (nu * (1 - e2) + height) * np.sin(phi)
    r, latc = np.hypot(rho, z), np.arctan2(z, rho)
    k = A_REF / r
    gs = {key: v * k ** (key[0] + 2) for key, v in g.items()}
    hs = {key: v * k ** (key[0] + 2) for key, v in h.items()}
    br, bt, bp = field(gs, hs, np.pi / 2 - latc, np.radians(lon), nmax)
    psi = phi - latc
    x = -bt * np.cos(psi) - br * np.sin(psi)
    zz = bt * np.sin(psi) - br * np.cos(psi)
    return float(x), float(bp), float(zz)
