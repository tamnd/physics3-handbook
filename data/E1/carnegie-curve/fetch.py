"""Fetch the paper of the Carnegie curve and write the extract.

Source: R. G. Harrison, "The Carnegie curve", Surveys in Geophysics 34 (2013) 209-232, doi 10.1007/s10712-012-9210-2,
published under the Creative Commons Attribution licence 2.0. The published version is in the repository of the
University of Reading, CentAUR, item 32889. Fetched on 2026-12-18.

The paper reanalyses the potential gradient (PG) of the atmosphere measured over the oceans on cruise VII of the
research ship Carnegie (1928-1929). The PG is the size of the vertical fair-weather field near the ground, in V/m;
the field points down. Table 4 gives, for the year and for 12 running groups of three months (NDJ, DJF, ..., OND),
the coefficients of the harmonic fit

    PG(t) = A0 + A1 sin(2 pi t/24 + p1) + A2 sin(4 pi t/24 + p2) + A3 sin(6 pi t/24 + p3) + A4 sin(8 pi t/24 + p4),

with t the universal time in hours and the phases p in degrees. Table 5 gives the hourly PG of the annual curve, from
the annual coefficients. The script checks the sign convention above: the annual coefficients give the 24 values of
Table 5 to within 1 V/m (the coefficients are rounded to 0.1).

Processing: the values of the two tables are typed below from the PDF. The script checks that each row appears in the
text of the PDF (pdftotext, if it is installed), then writes
  extract/coefficients.csv  the 13 rows of Table 4: season, A0..A4 (V/m), p1..p4 (degrees);
  extract/hourly.csv        for each hour of UT (0.5 to 23.5): the PG of Table 5, the PG of the annual coefficients,
                            and the least and largest PG of the 12 seasonal curves (V/m).
The PDF goes to a cache outside the repository ($XDG_CACHE_HOME/physics3/carnegie-curve).

Run: python fetch.py  (standard library only). It prints the checks and writes the extract, then SHA256SUMS (of the
extract only: the repository stamps the date of each download on a cover page, so the hash of the PDF changes).
"""
import csv
import hashlib
import math
import os
import shutil
import subprocess
import urllib.request

URL = "https://centaur.reading.ac.uk/32889/1/10.1007_s10712-012-9210-2.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "carnegie-curve")
OUT = os.path.join(HERE, "extract")

# Table 4: season, A0, A1, A2, A3, A4 (V/m), p1, p2, p3, p4 (degrees)
TABLE4 = [
    ("NDJ", 140.1, 25.6, 8.3, 1.9, 1.8, 197.4, 253.8, 209.4, 3.0),
    ("DJF", 147.8, 26.2, 6.3, 1.3, 2.1, 200.5, 257.6, 190.1, 345.0),
    ("JFM", 141.9, 24.7, 4.2, 1.8, 3.3, 195.9, 265.2, 195.3, 336.2),
    ("FMA", 139.4, 21.5, 3.7, 2.3, 3.1, 197.2, 267.2, 182.1, 328.9),
    ("MAM", 125.9, 22.6, 4.2, 2.3, 2.3, 174.1, 243.0, 176.8, 343.4),
    ("AMJ", 117.5, 20.5, 4.7, 4.0, 0.5, 161.3, 215.6, 133.0, 313.6),
    ("MJJ", 116.8, 19.7, 5.3, 3.9, 0.4, 158.0, 215.2, 132.2, 316.3),
    ("JJA", 102.5, 10.8, 12.8, 6.1, 1.3, 148.3, 167.5, 194.1, 86.7),
    ("JAS", 110.3, 8.7, 8.3, 3.3, 0.2, 166.0, 193.5, 206.1, 330.6),
    ("ASO", 119.4, 13.6, 7.0, 2.9, 0.6, 180.6, 206.4, 206.4, 326.5),
    ("SON", 126.4, 17.5, 7.4, 2.3, 1.1, 192.0, 241.9, 201.9, 331.6),
    ("OND", 138.9, 24.1, 8.8, 2.1, 1.2, 197.8, 252.0, 206.9, 4.9),
    ("Annual", 132.2, 20.4, 6.1, 2.2, 1.6, 191.2, 239.2, 193.7, 344.1),
]
# Table 5: the hourly PG of the Carnegie curve (V/m), UT 0.5, 1.5, ..., 23.5
TABLE5 = [118.1, 113.7, 111.4, 111.4, 113.5, 117.3, 121.2, 123.2, 123.0, 122.2, 123.3, 127.7,
          134.5, 141.2, 146.0, 148.6, 150.7, 153.3, 155.8, 156.1, 152.2, 144.3, 134.4, 125.1]


def pg(row, t):
    a, p = row[1:6], row[6:10]
    return a[0] + sum(a[n] * math.sin(2 * math.pi * n * t / 24 + math.radians(p[n - 1])) for n in range(1, 5))


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "harrison2013.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    # The repository stamps the date of the download on a cover page, so the hash of the PDF changes from one
    # download to the next. The check of the PDF is the check of its text below.
    print("pdf sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())
    return path


def check_text(path):
    if not shutil.which("pdftotext"):
        print("pdftotext not found: the typed rows are not checked against the PDF")
        return
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
    words = text.split()
    for row in TABLE4:
        want = [f"{v:.1f}" for v in row[1:]]
        hits = [i for i, w in enumerate(words) if w == row[0] and words[i + 1:i + 1 + len(want)] == want]
        assert hits, (row[0], want)
    s = " ".join(words)
    for v in TABLE5:
        assert f"{v:.1f}" in s, v
    print("Table 4 and Table 5 match the text of the PDF")


def main():
    check_text(fetch())
    hours = [h + 0.5 for h in range(24)]
    annual = TABLE4[-1]
    diff = max(abs(pg(annual, t) - v) for t, v in zip(hours, TABLE5))
    print(f"largest difference between Table 5 and the annual coefficients: {diff:.2f} V/m")
    assert diff < 1.0
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "coefficients.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["season", "A0_V_per_m", "A1_V_per_m", "A2_V_per_m", "A3_V_per_m", "A4_V_per_m",
                    "p1_deg", "p2_deg", "p3_deg", "p4_deg"])
        for row in TABLE4:
            w.writerow([row[0]] + [f"{v:.1f}" for v in row[1:]])
    with open(os.path.join(OUT, "hourly.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ut_h", "pg_table5_V_per_m", "pg_annual_fit_V_per_m", "pg_season_min_V_per_m",
                    "pg_season_max_V_per_m"])
        for t, v in zip(hours, TABLE5):
            seasons = [pg(r, t) for r in TABLE4[:-1]]
            w.writerow([f"{t:.1f}", f"{v:.1f}", f"{pg(annual, t):.1f}", f"{min(seasons):.1f}",
                        f"{max(seasons):.1f}"])
    names = ["extract/coefficients.csv", "extract/hourly.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
