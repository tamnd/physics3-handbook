"""Fetch the source of the miller-kusch-1955 data set and check the extract.

R. C. Miller and P. Kusch, "Velocity Distributions in Potassium and Thallium
Atomic Beams", Physical Review 99, 1314-1321 (1955). The article is not free
to read. The points come from page 26 of a lecture that draws its two plots
again as vector graphics: P. J. Grandinetti, Chapter 3: Kinetic Theory of
Gases.

The file in extract/:

  points.csv  134 points. metal is K (potassium) or Tl (thallium), run is the
              number of the run in the legend, v_over_vm the speed over the
              speed at the peak of the intensity, and intensity the intensity
              with the peak of the law at 20.

How the points were read: page 26 of the PDF was turned into an SVG with
pdftocairo -svg. Each marker is a path of its own (open circles, filled
triangles, open squares), and the middle of its box is the point. The lines
of the grid at the speeds 0.2 and 2.0 and at the intensities 0 and 20 give
the scale.

Use:
    python3 -I fetch.py DIR

The program downloads the PDF into DIR (a new, empty directory), checks its
SHA-256 against SHA256SUMS and then checks the extract. The PDF is not in
the repository.

Check of the extract (it needs no download): the number of points of each
run, the root-mean-square distance from the law 20 y^4 exp(2 (1 - y^2)), and
the distance from the same law with y^3 in place of y^4, each with its peak
at 20. Run 57 lies within 0.20 of the law. Run 31 is up to 1.72 away.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://www.grandinetti.org/teaching/physical/resources/LectureCh3.pdf"
PDF = "LectureCh3.pdf"
POINTS = "extract/points.csv"
HERE = os.path.dirname(os.path.abspath(__file__))
# run: number of points, largest distance from the law
WANT = {"57": (29, 0.20), "60": (28, 0.55), "31": (25, 1.72), "99": (26, 0.54), "97": (26, 0.77)}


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


def law(y, n=4):
    """The intensity y^n exp(n (1 - y^2) / 2), with its peak 20 at y = 1."""
    return 20 * y ** n * math.exp(n / 2 * (1 - y * y))


def check_extract():
    bad = 0
    if sha256(os.path.join(HERE, POINTS)) != sums()[POINTS]:
        print("checksum differs:", POINTS)
        bad += 1
    runs = {}
    with open(os.path.join(HERE, POINTS)) as f:
        for r in csv.DictReader(f):
            runs.setdefault(r["run"], []).append((float(r["v_over_vm"]), float(r["intensity"])))
    for run, (count, top) in WANT.items():
        p = runs.get(run, [])
        if len(p) != count:
            print("run", run, "has", len(p), "points, not", count)
            bad += 1
            continue
        far = max(abs(i - law(y)) for y, i in p)
        rms = [math.sqrt(sum((i - law(y, n)) ** 2 for y, i in p) / count) for n in (4, 3)]
        print("run", run, count, "points; largest distance", round(far, 2), "rms", round(rms[0], 2),
              "rms from the law with y^3", round(rms[1], 2))
        bad += far > top + 0.01
    return bad


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, PDF)
    if not os.path.exists(pdf):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req) as r, open(pdf, "wb") as f:
            f.write(r.read())
    if sha256(pdf) != sums()[PDF]:
        print("the PDF differs from the checked copy; compare the points by hand")
    return 1 if check_extract() else 0


if __name__ == "__main__":
    sys.exit(main())
