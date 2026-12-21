"""Fetch the World Magnetic Model 2025 and write the radial field of the Earth over a sphere and its flux.

The World Magnetic Model 2025 (WMM2025) of NOAA NCEI and the British Geological Survey gives the main field of
the Earth from 2025.0 to 2030.0 as a sum of spherical harmonics of degree 1 to 12, with Schmidt semi-normalised
coefficients g and h in nanotesla at 2025.0 and their rates of change in nanotesla each year. The reference
radius is a = 6371.2 km.

extract/wmm2025-coefficients.csv  The coefficients as published: degree n, order m, g and h in nT at 2025.0, and
                                  their rates dg and dh in nT each year.
extract/br-sphere.csv             The radial part B_r of the field of the model (outward positive), in microtesla,
                                  on the sphere r = a at 2025.0, at the centres of the cells of a grid of 5 by 5
                                  degrees (colatitude 2.5 to 177.5, longitude -177.5 to 177.5), with the area of
                                  each cell in square kilometres.
extract/flux.csv                  The outward flux of B through the sphere r = a at 2025.0, in weber: the sum of
                                  B_r dA over the cells where B_r > 0 (outward), over the cells where B_r < 0
                                  (inward), and the net sum, for grids of 5, 2, 1 and 0.5 degrees; and the same for
                                  the dipole part of the model (n = 1). The net flux of each term of the sum is zero,
                                  so the net sums show the error of the grid.

Use:
    python3 -I fetch.py DIR           download the model into DIR (a new, empty directory) and check
    python3 -I fetch.py DIR --write   the same, and write the extract again

The program compares the SHA-256 of the zip file and of the coefficient file with SHA256SUMS, compares the field
that it computes with the 100 test values of NCEI in the zip (X, Y and Z to 0.1 nT), and compares the files of
extract/ with what it computes from the coefficients.
"""

import csv
import hashlib
import io
import math
import os
import sys
import urllib.request
import zipfile

URL = "https://www.ncei.noaa.gov/sites/default/files/2024-12/WMM2025COF.zip"
ZIP = "WMM2025COF.zip"
COF = "WMM2025COF/WMM2025.COF"
TESTS = "WMM2025COF/WMM2025_TestValues.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
A_REF = 6371.2            # the reference radius of the WMM, km
WGS84_A = 6378.137        # the equatorial radius of the WGS84 ellipsoid, km
WGS84_B = 6356.7523142    # its polar radius, km
EPOCH = 2025.0


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def coefficients(text):
    """The rows (n, m, g, h, dg, dh) of the coefficient file."""
    rows = []
    for line in text.splitlines()[1:]:
        p = line.split()
        if len(p) != 6 or p[0].startswith("9999"):
            continue
        rows.append((int(p[0]), int(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5])))
    return rows


def at_time(rows, t, nmax=12):
    g, h = {}, {}
    for n, m, gc, hc, dg, dh in rows:
        if n <= nmax:
            g[(n, m)] = gc + (t - EPOCH) * dg
            h[(n, m)] = hc + (t - EPOCH) * dh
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


def spherical(g, h, r, theta, lon):
    """B_r, B_theta, B_phi in nT at the geocentric radius r (km), colatitude theta and longitude lon (rad)."""
    nmax = max(n for n, _ in g)
    P, dP = legendre(nmax, theta)
    Br = Bt = Bp = 0.0
    for n in range(1, nmax + 1):
        f = (A_REF / r) ** (n + 2)
        for m in range(0, n + 1):
            gc, hc = g[(n, m)], h[(n, m)]
            cm, sm = math.cos(m * lon), math.sin(m * lon)
            Br += (n + 1) * f * (gc * cm + hc * sm) * P[n][m]
            Bt -= f * (gc * cm + hc * sm) * dP[n][m]
            Bp += f * m * (gc * sm - hc * cm) * P[n][m] / math.sin(theta)
    return Br, Bt, Bp


def geodetic(g, h, lat_deg, lon_deg, height_km):
    """X, Y, Z in nT (north, east, down, geodetic frame) at a geodetic latitude, a longitude and a height."""
    lat, lon = math.radians(lat_deg), math.radians(lon_deg)
    a2, b2 = WGS84_A ** 2, WGS84_B ** 2
    sl, cl = math.sin(lat), math.cos(lat)
    rho = math.sqrt(a2 * cl * cl + b2 * sl * sl)
    zz = (height_km + b2 / rho) * sl
    xx = (height_km + a2 / rho) * cl
    r = math.hypot(xx, zz)
    theta = math.atan2(xx, zz)
    psi = (math.pi / 2 - theta) - lat
    Br, Bt, Bp = spherical(g, h, r, theta, lon)
    Xc, Yc, Zc = -Bt, Bp, -Br
    return Xc * math.cos(psi) - Zc * math.sin(psi), Yc, Xc * math.sin(psi) + Zc * math.cos(psi)


def test_values(rows, text):
    """The largest difference in nT between the model here and the test values of NCEI, and their number."""
    worst, count = 0.0, 0
    for line in text.splitlines():
        p = line.split()
        if not p or p[0].startswith("#"):
            continue
        t, hkm, lat, lon = (float(v) for v in p[:4])
        X, Y, Z = geodetic(*at_time(rows, t), lat, lon, hkm)
        worst = max(worst, abs(X - float(p[7])), abs(Y - float(p[8])), abs(Z - float(p[9])))
        count += 1
    return worst, count


def grid_flux(g, h, step):
    """The outward, inward and net flux in Wb of B through r = a, by cells of step degrees, and the cells."""
    nlat, nlon = round(180 / step), round(360 / step)
    a_m = A_REF * 1e3
    out = inw = 0.0
    cells = []
    dphi = math.radians(step)
    nmax = max(n for n, _ in g)
    for i in range(nlat):
        t1, t2 = math.radians(i * step), math.radians((i + 1) * step)
        tc = 0.5 * (t1 + t2)
        area = a_m ** 2 * (math.cos(t1) - math.cos(t2)) * dphi
        P = legendre(nmax, tc)[0]
        # B_r on r = a is a sum over m of A_m cos(m lon) + B_m sin(m lon); the row needs A_m and B_m once
        A = [sum((n + 1) * g[(n, m)] * P[n][m] for n in range(max(m, 1), nmax + 1)) for m in range(nmax + 1)]
        B = [sum((n + 1) * h[(n, m)] * P[n][m] for n in range(max(m, 1), nmax + 1)) for m in range(nmax + 1)]
        for j in range(nlon):
            lon = -180 + (j + 0.5) * step
            q = math.radians(lon)
            Br = sum(A[m] * math.cos(m * q) + B[m] * math.sin(m * q) for m in range(nmax + 1))
            flux = Br * 1e-9 * area
            if flux > 0:
                out += flux
            else:
                inw += flux
            cells.append((math.degrees(tc), lon, Br, area))
    return out, inw, out + inw, cells


def extract(rows):
    """The three tables of extract/ as lists of rows (header first)."""
    coef = [["n", "m", "g_nT", "h_nT", "dg_nT_per_yr", "dh_nT_per_yr"]]
    coef += [[n, m, f"{gc:.1f}", f"{hc:.1f}", f"{dg:.1f}", f"{dh:.1f}"] for n, m, gc, hc, dg, dh in rows]
    g, h = at_time(rows, EPOCH)
    gd = {k: (v if k[0] == 1 else 0.0) for k, v in g.items()}
    hd = {k: (v if k[0] == 1 else 0.0) for k, v in h.items()}
    flux = [["model", "grid_deg", "cells", "outward_Wb", "inward_Wb", "net_Wb"]]
    sphere = None
    for name, gg, hh in (("WMM2025", g, h), ("dipole n=1", gd, hd)):
        for step in (5.0, 2.0, 1.0, 0.5):
            out, inw, net, cells = grid_flux(gg, hh, step)
            flux.append([name, f"{step:g}", len(cells), f"{out:.6e}", f"{inw:.6e}", f"{net:.3e}"])
            if name == "WMM2025" and step == 5.0:
                sphere = [["colat_deg", "lon_deg", "Br_uT", "area_km2"]]
                sphere += [[f"{tc:.1f}", f"{lon:.1f}", f"{Br / 1000:.4f}", f"{area / 1e6:.2f}"]
                           for tc, lon, Br, area in cells]
    return {"wmm2025-coefficients.csv": coef, "br-sphere.csv": sphere, "flux.csv": flux}


def main(folder, write=False):
    bad = 0
    path = os.path.join(folder, ZIP)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    want = sums()
    with open(path, "rb") as f:
        data = f.read()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        cof, tests = z.read(COF), z.read(TESTS)
    for name, blob in ((ZIP, data), (os.path.basename(COF), cof)):
        ok = sha256(blob) == want[name]
        bad += not ok
        print(f"{name}: sha256 {'matches' if ok else 'DIFFERS: ' + sha256(blob)}")
    rows = coefficients(cof.decode())
    worst, count = test_values(rows, tests.decode())
    ok = count == 100 and worst < 0.1
    bad += not ok
    print(f"{count} test values of NCEI: largest difference {worst:.4f} nT ({'ok' if ok else 'TOO LARGE'})")
    tables = extract(rows)
    for name, table in tables.items():
        full = os.path.join(HERE, "extract", name)
        if write:
            with open(full, "w", newline="") as f:
                csv.writer(f, lineterminator="\n").writerows(table)
            print(f"wrote extract/{name}")
        with open(full, newline="") as f:
            mine = list(csv.reader(f))
        if mine != [[str(v) for v in row] for row in table]:
            print(f"extract/{name} differs from the model")
            bad += 1
        ok = sha256(open(full, "rb").read()) == want.get("extract/" + name)
        bad += not ok
        print(f"extract/{name}: sha256 {'matches' if ok else 'DIFFERS'}")
    print("all checks pass" if not bad else f"{bad} checks fail")
    return bad


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] != "--write"):
        sys.exit(__doc__)
    sys.exit(1 if main(sys.argv[1], len(sys.argv) == 3) else 0)
