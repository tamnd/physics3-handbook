"""Fetch the typical stopping distances of The Highway Code and check the extract that S14 uses.

Source: Department for Transport, The Highway Code, Rule 126 ("Stopping distances"), on GOV.UK at
https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158 .
The rule links to the diagram "Typical stopping distances" as a PDF of one page (URL below). The PDF holds only a
picture (a JPEG of 2347 x 774 pixels) and no text, so the numbers in extract/stopping.csv were typed once by hand
from the picture, on 22 December 2026. For each speed the diagram gives the speed in mph and in km/h, the thinking
distance and the braking distance in metres, the overall stopping distance in metres and in feet, and the overall
distance in car lengths of 4 metres (13 feet).

The script downloads the PDF to a cache outside the repository ($XDG_CACHE_HOME/physics3/highway-code-stopping),
checks its SHA-256 and its title, and writes the picture there with pdfimages (poppler-utils) so that a reader can
check the typed numbers by eye. Then it checks the extract against itself: the thinking and the braking distance add
up to the overall distance, the feet agree with the metres (1 ft = 0.3048 m) to the rounding of the diagram, the km/h
are the mph times 1.6 rounded, and the thinking distance grows in proportion to the speed.

Run: python fetch.py  (needs pdfinfo and pdfimages). It prints the checks, the path of the picture and the speeds in
m/s (1 mph = 0.44704 m/s exactly), and writes SHA256SUMS.
"""
import csv
import hashlib
import os
import subprocess
import urllib.request

URL = "https://assets.publishing.service.gov.uk/media/65f97642aa9b760011fbda4e/the-highway-code-stopping-distances.pdf"
SHA = "2d98ec18e65c076effc2f07c71d4ca2cd32709ae4df221d65b833ad0fc4a030c"
NAME = "the-highway-code-stopping-distances.pdf"
TITLE = "The Highway Code - Typical stopping distances"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "highway-code-stopping")
OUT = os.path.join(HERE, "extract")
MPH = 0.44704   # m/s, exact: 1609.344 m in 3600 s
FT = 0.3048     # m, exact


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    assert sha(path) == SHA, "the PDF changed: check the numbers by hand before you update SHA"
    return path


def rows():
    with open(os.path.join(OUT, "stopping.csv"), newline="", encoding="utf-8") as f:
        return [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    pdf = get()
    info = subprocess.run(["pdfinfo", pdf], check=True, capture_output=True, text=True).stdout
    assert f"Title:           {TITLE}" in info and "Pages:           1" in info, info
    subprocess.run(["pdfimages", "-j", pdf, os.path.join(RAW, "diagram")], check=True)
    print("the picture to check by eye:", os.path.join(RAW, "diagram-000.jpg"))
    table = rows()
    assert [r["speed_mph"] for r in table] == [20, 30, 40, 50, 60, 70]
    for r in table:
        assert r["thinking_m"] + r["braking_m"] == r["stopping_m"], r
        assert abs(r["stopping_ft"] * FT - r["stopping_m"]) < 1.5, r
        assert r["speed_kmh"] == round(1.6 * r["speed_mph"]), r
        assert 20 * r["thinking_m"] == 6 * r["speed_mph"], r
        assert abs(4 * r["car_lengths"] - r["stopping_m"]) <= 2, r
        v = MPH * r["speed_mph"]
        print(f"{r['speed_mph']:3d} mph = {v:6.3f} m/s  thinking {r['thinking_m']:3d} m  braking {r['braking_m']:3d} m"
              f"  stopping {r['stopping_m']:3d} m  t = {r['thinking_m'] / v:.3f} s"
              f"  a = {v * v / (2 * r['braking_m']):.2f} m/s^2")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{SHA}  raw/{NAME}\n")
        f.write(f"{sha(os.path.join(OUT, 'stopping.csv'))}  extract/stopping.csv\n")
