"""Fetch the IGRF-14 coefficients and check the table of the field of the Earth at some cities.

The International Geomagnetic Reference Field, 14th generation (IGRF-14), of the International Association of
Geomagnetism and Aeronomy (IAGA), gives the main field of the Earth as a sum of spherical harmonics of degree 1 to
13, with Schmidt semi-normalised coefficients g and h in nanotesla. For 2025 to 2030 it gives the coefficients at
2025.0 and their rate of change (the secular variation, in nanotesla each year). This program uses
2025.0 + (t - 2025.0) * SV.

extract/sites.csv  The field at the ground (height 0 above the WGS84 ellipsoid) on 1 January 2026 (t = 2026.0),
                   at 14 cities. For each row: the city; the geodetic latitude and the longitude in degrees (north
                   and east positive); the north X, east Y and down Z parts of B in microtesla; the horizontal part
                   H, the size F, the declination D (east of true north) and the inclination or dip I (down
                   positive) in degrees; and the geomagnetic latitude lat_m in degrees, the latitude measured from
                   the dipole axis of the same model (the degree 1 terms).

Use:
    python3 -I fetch.py DIR       download the coefficients into DIR (a new, empty directory) and check
    python3 -I fetch.py DIR --write   the same, and write extract/sites.csv again

The program compares the SHA-256 of the coefficient file with SHA256SUMS, computes the field at each city
from the coefficients, and compares it with extract/sites.csv to 0.01 microtesla and 0.01 degree.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf14coeffs.txt"
NAME = "igrf14coeffs.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
EPOCH = 2026.0
A_REF = 6371.2            # the reference radius of the IGRF, km
WGS84_A = 6378.137        # the equatorial radius of the WGS84 ellipsoid, km
WGS84_B = 6356.7523142    # its polar radius, km

SITES = [
    ("Reykjavik", 64.15, -21.94),
    ("London", 51.51, -0.13),
    ("Moscow", 55.76, 37.62),
    ("New York", 40.71, -74.01),
    ("Beijing", 39.90, 116.40),
    ("Tokyo", 35.68, 139.69),
    ("Hanoi", 21.03, 105.85),
    ("Ho Chi Minh City", 10.82, 106.63),
    ("Singapore", 1.35, 103.82),
    ("Nairobi", -1.29, 36.82),
    ("Sao Paulo", -23.55, -46.63),
    ("Cape Town", -33.92, 18.42),
    ("Sydney", -33.87, 151.21),
    ("Hobart", -42.88, 147.33),
]
FIELDS = ["city", "lat_deg", "lon_deg", "X_uT", "Y_uT", "Z_uT", "H_uT", "F_uT", "D_deg", "I_deg", "lat_m_deg"]


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def coefficients(path, t):
    """The coefficients g[n][m] and h[n][m] in nT at the time t, from the 2025.0 column and the SV column."""
    g, h = {}, {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if not p or p[0] not in ("g", "h"):
                continue
            n, m = int(p[1]), int(p[2])
            value = float(p[-2]) + (t - 2025.0) * float(p[-1])
            (g if p[0] == "g" else h)[(n, m)] = value
    return g, h


def legendre(nmax, theta):
    """The Schmidt semi-normalised functions P[n][m](cos theta) and their derivatives in theta."""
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


def field(g, h, lat_deg, lon_deg, height_km=0.0):
    """X, Y, Z in nT (north, east, down, geodetic frame) at a geodetic latitude, a longitude and a height."""
    lat, lon = math.radians(lat_deg), math.radians(lon_deg)
    # geodetic to geocentric
    a2, b2 = WGS84_A ** 2, WGS84_B ** 2
    sl, cl = math.sin(lat), math.cos(lat)
    rho = math.sqrt(a2 * cl * cl + b2 * sl * sl)
    zz = (height_km + b2 / rho) * sl
    xx = (height_km + a2 / rho) * cl
    r = math.hypot(xx, zz)
    theta = math.atan2(xx, zz)                  # geocentric colatitude
    psi = (math.pi / 2 - theta) - lat           # geocentric minus geodetic latitude (negative in the north)
    nmax = max(n for n, _ in g)
    P, dP = legendre(nmax, theta)
    Br = Bt = Bp = 0.0
    for n in range(1, nmax + 1):
        f = (A_REF / r) ** (n + 2)
        for m in range(0, n + 1):
            gc, hc = g[(n, m)], h.get((n, m), 0.0)
            cm, sm = math.cos(m * lon), math.sin(m * lon)
            Br += (n + 1) * f * (gc * cm + hc * sm) * P[n][m]
            Bt -= f * (gc * cm + hc * sm) * dP[n][m]
            Bp += f * m * (gc * sm - hc * cm) * P[n][m] / math.sin(theta)
    Xc, Yc, Zc = -Bt, Bp, -Br                   # geocentric north, east, down
    X = Xc * math.cos(psi) - Zc * math.sin(psi)  # turn the frame by psi to the geodetic north and down
    Z = Xc * math.sin(psi) + Zc * math.cos(psi)
    return X, Yc, Z


def dipole_latitude(g, h, lat_deg, lon_deg):
    """The latitude from the axis of the dipole of the degree 1 terms, from the geocentric position."""
    g10, g11, h11 = g[(1, 0)], g[(1, 1)], h[(1, 1)]
    m = math.sqrt(g10 ** 2 + g11 ** 2 + h11 ** 2)
    axis = (-g11 / m, -h11 / m, -g10 / m)       # the unit vector toward the north geomagnetic pole
    lat = math.radians(lat_deg)
    latc = math.atan((WGS84_B / WGS84_A) ** 2 * math.tan(lat))
    lon = math.radians(lon_deg)
    p = (math.cos(latc) * math.cos(lon), math.cos(latc) * math.sin(lon), math.sin(latc))
    return math.degrees(math.asin(sum(a * b for a, b in zip(axis, p))))


def table(path):
    g, h = coefficients(path, EPOCH)
    out = []
    for city, lat, lon in SITES:
        X, Y, Z = field(g, h, lat, lon)
        H = math.hypot(X, Y)
        F = math.hypot(H, Z)
        out.append({
            "city": city, "lat_deg": f"{lat:.2f}", "lon_deg": f"{lon:.2f}",
            "X_uT": f"{X / 1000:.2f}", "Y_uT": f"{Y / 1000:.2f}", "Z_uT": f"{Z / 1000:.2f}",
            "H_uT": f"{H / 1000:.2f}", "F_uT": f"{F / 1000:.2f}",
            "D_deg": f"{math.degrees(math.atan2(Y, X)):.2f}", "I_deg": f"{math.degrees(math.atan2(Z, H)):.2f}",
            "lat_m_deg": f"{dipole_latitude(g, h, lat, lon):.2f}",
        })
    return out


def main(folder, write=False):
    bad = 0
    path = os.path.join(folder, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    got = sha256(path)
    ok = got == sums()[NAME]
    bad += not ok
    print(f"{NAME}: sha256 {'matches' if ok else 'DIFFERS: ' + got}")
    rows = table(path)
    name = os.path.join(HERE, "extract", "sites.csv")
    if write:
        with open(name, "w", newline="") as f:
            w = csv.DictWriter(f, FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print("wrote extract/sites.csv")
    with open(name, newline="") as f:
        mine = list(csv.DictReader(f))
    if len(mine) != len(rows):
        print(f"extract has {len(mine)} rows; the model gives {len(rows)}")
        bad += 1
    for a, b in zip(rows, mine):
        if a["city"] != b["city"] or any(abs(float(a[k]) - float(b[k])) > 0.011 for k in FIELDS[1:]):
            print("row differs:", a, b)
            bad += 1
    print("all checks pass" if not bad else f"{bad} checks fail")
    return bad


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] != "--write"):
        sys.exit(__doc__)
    sys.exit(1 if main(sys.argv[1], len(sys.argv) == 3) else 0)
