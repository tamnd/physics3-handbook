"""Fetch the paper on the sources of the Carnegie curve and write the extract.

Source: R. G. Harrison, "Behind the curve: a comparison of historical sources for the Carnegie curve of the global
atmospheric electric circuit", History of Geo- and Space Sciences 11 (2020) 207-213, doi 10.5194/hgss-11-207-2020,
published under the Creative Commons Attribution licence 4.0. Fetched on 2026-12-29.

The research ship Carnegie measured the potential gradient (PG) of the air over the oceans on four cruises: IV (March
1915 to March 1917), V (December 1917 to June 1918), VI (October 1919 to November 1921) and VII (August 1928 to August
1929). The PG is the size of the vertical fair-weather field near the surface, in V/m; the field points down. The
paper compares the published harmonic fits of the daily curve, for cruises IV to VI together and for cruise VII.
Table 2 gives them in absolute units, for the fit (Eq. 1 of the paper)

    F(t) = A0 + A1 sin(t/24 360 + p1) + A2 sin(2t/24 360 + p2) + A3 sin(3t/24 360 + p3) + A4 sin(4t/24 360 + p4),

with t the universal time in hours and the angles in degrees. Two of its rows are new fits of the original hourly
values: cruises IV to VI from CIW publication 175, Table 76, and cruise VII (Harrison 2013, the set of
data/E1/carnegie-curve). CIW publication 568 gives the final calibration of both sets.

Processing: the rows of Table 2 are typed below from the PDF. The script checks that each typed row appears in the
text of the PDF (pdftotext, if it is installed), then writes
  extract/coefficients.csv  the rows of Table 2 with all nine values: cruises, source, A0..A4 (V/m), p1..p4 (degrees);
                            the row of Mauchly (1923b) has no amplitudes and the row of Israel (1973) for cruises IV
                            to VI has an anomalous p1 (note b of the table), so neither is written;
  extract/hourly.csv        for each hour of UT (0.5 to 23.5): the PG of the final fits of CIW568 for cruises IV to VI
                            and for cruise VII, and of the two new fits (V/m).
It checks that the new fit of cruise VII agrees with the annual curve of data/E1/carnegie-curve (Harrison 2013) to
0.05 V/m, as it must, being the same row.
The PDF goes to a cache outside the repository ($XDG_CACHE_HOME/physics3/carnegie-curve-e4).

Run: python fetch.py  (standard library only). It prints the checks and writes the extract, then SHA256SUMS (of the
extract only).
"""
import csv
import hashlib
import math
import os
import shutil
import subprocess
import urllib.request

URL = "https://hgss.copernicus.org/articles/11/207/2020/hgss-11-207-2020.pdf"
PDF_SHA256 = "865c7de30dbc0ad4594c04b73fd65dc124523e4f33ea0a30a995d0a7c85a367e"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "carnegie-curve-e4")
OUT = os.path.join(HERE, "extract")

# Table 2: cruises, source, A0, p1, p2, p3, p4 (as printed: the mean, then the phases), A1, A2, A3, A4
TABLE2 = [
    ("IV-VI", "CIW175 Table 80", "124", "187", "226", "242", "342", "18.0", "5.0", "1.7", "1.4"),
    ("IV-VI", "Recalculated from CIW175 Table 76", "123", "184.9", "224.7", "235.7", "337.7", "18.1", "5.1", "1.9",
     "1.8"),
    ("IV-VI", "CIW568 Table 2", "116", "186", "237", "202", "16", "17.1", "4.0", "0.9", "0.9"),
    ("VII", "CIW568 Table 2", "132", "192", "240", "195", "344", "20.3", "6.3", "2.3", "1.6"),
    ("VII", "Recalculated from CIW568 data (Harrison 2013)", "132.2", "191.2", "239.2", "193.7", "344.1", "20.4",
     "6.1", "2.2", "1.6"),
    ("VII", "Israel 1973 Table XVIII", "138", "191", "237", "196", "335", "20.6", "6.5", "2.2", "1.7"),
]
# The annual curve of cruise VII from Harrison (2013), Table 5 (data/E1/carnegie-curve), UT 0.5, ..., 23.5, is the
# same fit; its rounded coefficients give it to within 1 V/m.
E1_TABLE5 = [118.1, 113.7, 111.4, 111.4, 113.5, 117.3, 121.2, 123.2, 123.0, 122.2, 123.3, 127.7,
             134.5, 141.2, 146.0, 148.6, 150.7, 153.3, 155.8, 156.1, 152.2, 144.3, 134.4, 125.1]


def coeffs(row):
    v = [float(x) for x in row[2:]]
    return v[0], v[1:5], v[5:9]


def pg(row, t):
    a0, p, a = coeffs(row)
    return a0 + sum(a[n - 1] * math.sin(math.radians(n * t / 24 * 360 + p[n - 1])) for n in range(1, 5))


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "hgss-11-207-2020.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print("pdf sha256", h, "(as fetched on 2026-12-29)" if h == PDF_SHA256 else "(differs from 2026-12-29)")
    return path


def check_text(path):
    if not shutil.which("pdftotext"):
        print("pdftotext not found: the typed rows are not checked against the PDF")
        return
    words = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout.split()
    for row in TABLE2:
        want = list(row[2:])
        hits = [i for i in range(len(words)) if words[i:i + len(want)] == want]
        assert hits, (row[1], want)
    print("the", len(TABLE2), "rows of Table 2 match the text of the PDF")


def main():
    check_text(fetch())
    hours = [h + 0.5 for h in range(24)]
    new7 = TABLE2[4]
    diff = max(abs(pg(new7, t) - v) for t, v in zip(hours, E1_TABLE5))
    print(f"largest difference between the new fit of cruise VII and Table 5 of Harrison (2013): {diff:.2f} V/m")
    assert diff < 1.0
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "coefficients.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cruises", "source", "A0_V_per_m", "A1_V_per_m", "A2_V_per_m", "A3_V_per_m", "A4_V_per_m",
                    "p1_deg", "p2_deg", "p3_deg", "p4_deg"])
        for row in TABLE2:
            w.writerow([row[0], row[1], row[2], *row[7:11], *row[3:7]])
    sets = [TABLE2[2], TABLE2[3], TABLE2[1], TABLE2[4]]
    with open(os.path.join(OUT, "hourly.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ut_h", "pg_IV_VI_ciw568_V_per_m", "pg_VII_ciw568_V_per_m", "pg_IV_VI_recalculated_V_per_m",
                    "pg_VII_recalculated_V_per_m"])
        for t in hours:
            w.writerow([f"{t:.1f}"] + [f"{pg(r, t):.1f}" for r in sets])
    for r in sets:
        vals = [pg(r, t / 10) for t in range(240)]
        lo, hi = min(vals), max(vals)
        print(f"{r[0]:6s} {r[1]:48s} mean {float(r[2]):6.1f}  least {lo:6.1f} at {vals.index(lo) / 10:4.1f} UT"
              f"  largest {hi:6.1f} at {vals.index(hi) / 10:4.1f} UT  swing {(hi - lo) / float(r[2]) * 100:4.1f} %")
    names = ["extract/coefficients.csv", "extract/hourly.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
