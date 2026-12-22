"""Fetch the sources of the onnes1911 data set and check it.

H. Kamerlingh Onnes, Communication 122b, "The disappearance of the
resistance of mercury", KNAW Proceedings 14 I, 113-115 (1911), and
Communication 124c, "On the sudden change in the rate at which the
resistance of mercury disappears", KNAW Proceedings 14 II, 818-821
(1912). Both are in the KNAW Digital Library.

  comm122b.csv  The values in the text of Communication 122b (page 114):
                T_K, R_ohm, kind (value or upper, an upper limit) and a
                note.
  comm124c.csv  The six points of the figure of Communication 124c
                (page 820), read from a scan at 300 dots per inch. The
                scales were set from the marked values of the axes, near
                4.0 K to 4.4 K and 0 to 0.15 ohm. Columns
                T_K, R_ohm, the reading errors u_T_K and u_R_ohm, and kind
                (point, or below_1e-5 for the points that the figure puts
                below 1e-5 ohm; their R_ohm is 0).

Use:
    python3 -I fetch.py DIR

The program downloads the two PDFs into DIR (a new, empty directory),
checks their SHA-256 against SHA256SUMS and then runs the checks of the
extract. The PDFs are not in the repository.

Checks (on the extract only): the checksums of the CSV files; the ratios
that the text of 122b states (0.084 ohm is 0.0021 of the solid value
39.7 ohm, and 230 micro-ohm is about 1e-5 of it); the points of 124c
above the jump grow with T.
"""

import csv
import hashlib
import os
import sys
import urllib.request

BASE = "https://dwc.knaw.nl/DL/publications/"
PDFS = ("PU00013124.pdf", "PU00013242.pdf")
TABLES = ("extract/comm122b.csv", "extract/comm124c.csv")
HERE = os.path.dirname(os.path.abspath(__file__))


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
    return h.hexdigest()


def check_extract():
    bad = 0
    want = sums()
    for name in TABLES:
        if sha256(os.path.join(HERE, name)) != want[name]:
            print("checksum differs:", name)
            bad += 1
    with open(os.path.join(HERE, TABLES[0])) as f:
        rows = list(csv.DictReader(f))
    solid = float(rows[1]["R_ohm"])
    r43 = float(rows[2]["R_ohm"])
    r42 = float(rows[3]["R_ohm"])
    if abs(r43 / solid - 0.0021) > 0.0001:
        print("4.3 K ratio", r43 / solid)
        bad += 1
    if not 0.3e-5 < r42 / solid < 3e-5:
        print("4.2 K ratio", r42 / solid)
        bad += 1
    with open(os.path.join(HERE, TABLES[1])) as f:
        pts = [(float(r["T_K"]), float(r["R_ohm"])) for r in csv.DictReader(f) if r["kind"] == "point"]
    for (t0, r0), (t1, r1) in zip(pts, pts[1:]):
        if t1 <= t0 or r1 <= r0:
            print("124c not growing at", t1)
            bad += 1
    print(len(rows), "values of 122b;", len(pts), "points of 124c above the jump")
    return bad


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    want = sums()
    for name in PDFS:
        pdf = os.path.join(out, name)
        if not os.path.exists(pdf):
            req = urllib.request.Request(BASE + name, headers={"User-Agent": "Mozilla/5.0 (data check)"})
            with urllib.request.urlopen(req) as r, open(pdf, "wb") as f:
                f.write(r.read())
        if sha256(pdf) != want[name]:
            print(name, "differs from the checked copy; compare the values by hand")
    return 1 if check_extract() else 0


if __name__ == "__main__":
    sys.exit(main())
