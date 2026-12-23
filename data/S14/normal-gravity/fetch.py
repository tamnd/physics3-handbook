"""Fetch the report NIMA TR8350.2 (WGS 84, third edition, amendment 1 of 3 January 2000) and write the extract of S14
Chapter 9 (sec:wgt-weight): the normal gravity on the WGS 84 ellipsoid against the latitude.

Source: National Imagery and Mapping Agency, Department of Defense World Geodetic System 1984: Its Definition and
Relationships with Local Geodetic Systems, Technical Report TR8350.2, third edition, amendment 1, 3 January 2000.
The copy is the mirror that refs/nima2000.yaml names (https://gis-lab.info/docs/nima-tr8350.2-wgs84fin.pdf), a PDF of
175 pages. Fetched on 2026-12-23.

The method. The report gives the normal gravity on the surface of the ellipsoid by the closed formula of Somigliana,
its Equation (4-1):

    gamma = gamma_e (1 + k sin^2 phi) / sqrt(1 - e^2 sin^2 phi),

with phi the geodetic latitude. The constants come from the report:

    gamma_e = 9.7803253359 m/s^2      Table 3.4, normal gravity at the equator (on the ellipsoid)
    gamma_p = 9.8321849378 m/s^2      Table 3.4, normal gravity at the pole (on the ellipsoid)
    k       = 0.00193185265241        Table 3.4, normal gravity formula constant
    e^2     = 6.69437999014e-3        Table 3.3, first eccentricity squared
    a       = 6378137.0 m             Table 3.1, semi-major axis
    1/f     = 298.257223563           Table 3.1, reciprocal of flattening

The script checks that the PDF has the SHA-256 below, so the constants are those of the copy that was read. If the
program pdftotext (poppler) is on the PATH, it also checks that the text of the PDF holds each constant. It then checks
that the formula gives gamma_p at the pole and that k = b gamma_p / (a gamma_e) - 1 with b = a (1 - f), as the report
says under Equation (4-1).

The extract has the latitudes 0 to 90 degrees in steps of 5 degrees, and five places that the text names, with the
latitude of the centre of each city rounded to 0.01 degree. The normal gravity is a value on the ellipsoid, at sea
level, of a smooth model Earth. It leaves out the height of a place and the rocks under it, which change the
measured g by about 1e-3 m/s^2 in most places. The values are rounded to 1e-6 m/s^2.

Run: python fetch.py  (standard library; pdftotext if it is there). The cache is $XDG_CACHE_HOME/physics3/normal-gravity.
"""
import csv
import hashlib
import math
import os
import shutil
import subprocess
import urllib.request

URL = "https://gis-lab.info/docs/nima-tr8350.2-wgs84fin.pdf"
PDF_SHA256 = "831093a17398000d14c65197ea910843cc80522b7585278ec686b09c6bfcdd13"
GAMMA_E = 9.7803253359         # m/s^2, Table 3.4
GAMMA_P = 9.8321849378         # m/s^2, Table 3.4
K = 0.00193185265241           # Table 3.4
E2 = 6.69437999014e-3          # Table 3.3
A = 6378137.0                  # m, Table 3.1
INV_F = 298.257223563          # Table 3.1
IN_PDF = ["9.7803253359", "9.8321849378", "0.00193185265241", "6.69437999014", "6378137.0", "298.257223563",
          "Somigliana"]
PLACES = [("Singapore", 1.35), ("Ho Chi Minh City", 10.82), ("Hanoi", 21.03), ("Oslo", 59.91),
          ("North Pole", 90.0)]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "normal-gravity")
OUT = os.path.join(HERE, "extract", "normal-gravity.csv")


def fetch() -> str:
    path = os.path.join(RAW, "nima-tr8350.2-wgs84fin.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    assert digest == PDF_SHA256, f"the PDF has SHA-256 {digest}, not the copy that was read"
    return path


def gamma(phi_deg: float) -> float:
    """The normal gravity on the WGS 84 ellipsoid at the geodetic latitude phi, Equation (4-1), in m/s^2."""
    s = math.sin(math.radians(phi_deg)) ** 2
    return GAMMA_E * (1 + K * s) / math.sqrt(1 - E2 * s)


def main():
    os.makedirs(RAW, exist_ok=True)
    pdf = fetch()
    if shutil.which("pdftotext"):
        text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
        for s in IN_PDF:
            assert s in text, f"{s} is not in the text of the report"
        print("the constants are in the text of the report")
    else:
        print("pdftotext is not on the PATH: the constants were checked only through the SHA-256 of the PDF")
    b = A * (1 - 1 / INV_F)
    assert abs(b - 6356752.3142) < 1e-4                        # Table 3.3, semi-minor axis
    assert abs(b * GAMMA_P / (A * GAMMA_E) - 1 - K) < 1e-11    # k under (4-1), to the digits of gamma
    assert abs(gamma(0) - GAMMA_E) < 1e-12 and abs(gamma(90) - GAMMA_P) < 1e-9
    rows = [("", float(p)) for p in range(0, 91, 5)] + PLACES
    rows.sort(key=lambda r: (r[1], r[0]))
    out = [(name, f"{phi:.2f}", f"{gamma(phi):.6f}") for name, phi in rows]
    gs = [gamma(phi) for _, phi in rows]
    assert all(x <= y for x, y in zip(gs, gs[1:])) and len(out) == 24
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["place", "latitude_deg", "normal_gravity_m_s2"])
        w.writerows(out)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the constants")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/normal-gravity.csv\n")
    print(f"{len(out)} rows, from {gamma(0):.6f} m/s^2 at the equator to {gamma(90):.6f} m/s^2 at the pole")
    for name, phi in PLACES:
        print(f"{name}: {phi:.2f} degrees, {gamma(phi):.6f} m/s^2")


if __name__ == "__main__":
    main()
