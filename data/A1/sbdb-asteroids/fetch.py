"""Fetch the semi-major axes of the numbered asteroids from the JPL Small-Body Database and count them in bins.

Source: the SBDB Query API of the Solar System Dynamics group of JPL, https://ssd-api.jpl.nasa.gov/sbdb_query.api,
with the field a (the semi-major axis of the osculating orbit, in au) for every numbered asteroid (sb-kind=a, sb-ns=n).
Fetched on 2026-12-22: 895 910 asteroids. The database grows every month, so a later query gives more of them.

The extracts:
- extract/a-histogram.csv: the number of asteroids with a in each bin of 0.01 au from 1.50 au to 5.50 au, the bin
  [lo, lo + 0.01). The database prints a to three decimals or fewer, so no value sits near the edge of a bin
  except by rounding, which moves an asteroid by one bin at most.
- extract/a-zones.csv: the number of asteroids in wide zones of a, from the near-Earth asteroids to the scattered
  objects beyond 50 au, for the counts of the text.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/sbdb-asteroids.
"""
import csv
import hashlib
import json
import os
import urllib.request

URL = "https://ssd-api.jpl.nasa.gov/sbdb_query.api?fields=a&sb-kind=a&sb-ns=n"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "sbdb-asteroids")
OUT_HIST = os.path.join(HERE, "extract", "a-histogram.csv")
OUT_ZONES = os.path.join(HERE, "extract", "a-zones.csv")
HEAD = "# JPL SBDB Query API, the numbered asteroids, fetched 2026-12-22, by data/A1/sbdb-asteroids/fetch.py\n"

LO, HI, STEP = 150, 550, 1  # the bins, in hundredths of an au
ZONES = [
    ("inside 1.0 au", 0.0, 1.0),
    ("1.0 to 2.0 au", 1.0, 2.0),
    ("main belt, 2.0 to 3.3 au", 2.0, 3.3),
    ("3.3 to 4.9 au", 3.3, 4.9),
    ("Trojans of Jupiter, 4.9 to 5.5 au", 4.9, 5.5),
    ("5.5 to 30 au", 5.5, 30.0),
    ("Kuiper belt, 30 to 50 au", 30.0, 50.0),
    ("beyond 50 au", 50.0, float("inf")),
]


def fetch() -> list[float]:
    path = os.path.join(RAW, "sbdb-a-numbered.json")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    d = json.load(open(path, encoding="utf-8"))
    assert d["fields"] == ["a"], d["fields"]
    a = [float(row[0]) for row in d["data"] if row[0] is not None]
    assert len(a) == int(d["count"]), (len(a), d["count"])
    return a


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.dirname(OUT_HIST), exist_ok=True)
    a = fetch()
    counts = {k: 0 for k in range(LO, HI, STEP)}
    for x in a:
        k = int(round(x * 1000)) // 10  # the hundredths of an au, from the printed thousandths
        if LO <= k < HI:
            counts[k] += 1
    with open(OUT_HIST, "w", newline="", encoding="utf-8") as f:
        f.write(HEAD)
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["a_lo_au", "count"])
        for k in sorted(counts):
            w.writerow([f"{k / 100:.2f}", counts[k]])
    with open(OUT_ZONES, "w", newline="", encoding="utf-8") as f:
        f.write(HEAD)
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["zone", "a_lo_au", "a_hi_au", "count"])
        for name, lo, hi in ZONES:
            w.writerow([name, lo, "" if hi == float("inf") else hi, sum(1 for x in a if lo <= x < hi)])
        w.writerow(["all", "", "", len(a)])
    check_sums()


def check_sums():
    """Compare the extracts with SHA256SUMS, when it exists."""
    path = os.path.join(HERE, "SHA256SUMS")
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        want, name = line.split()
        got = hashlib.sha256(open(os.path.join(HERE, name), "rb").read()).hexdigest()
        print(("ok      " if got == want else "CHANGED ") + name)


if __name__ == "__main__":
    main()
