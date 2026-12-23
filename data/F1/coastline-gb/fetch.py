"""Fetch the coastline of Great Britain from Natural Earth, 1:10m (F1 Chapter 9).

Source: Natural Earth, the 1:10m physical vector layer "Coastline", version 5.1.2, in the GeoJSON form of the
repository of the project, https://github.com/nvkelso/natural-earth-vector . Natural Earth is in the public domain.

The layer is a set of lines. The coastline of Great Britain is the closed line around the point 2.0 degrees West,
53.0 degrees North, the one line of the layer that goes round that point. The script writes two files:

- extract/gb.csv: the points of that line in their order, longitude and latitude in degrees (WGS 84), as the
  layer gives them (six decimals). The last point is the first one again, so the line is closed.
- extract/conditions.json: the source, its SHA-256, the time of the download and the size of the line.

Run: python fetch.py           downloads the layer, writes the two files and SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""
import csv
import datetime
import hashlib
import json
import os
import sys
import urllib.request

URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/"
       "geojson/ne_10m_coastline.geojson")
SOURCE_SHA = "6f75ae0e0de157b14946e2255eb1f5486d9a13819032e26d4610852d296788f6"
INSIDE = (-2.0, 53.0)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("gb.csv", "conditions.json")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def goes_round(line, p):
    """True when the closed line goes round the point p (the even-odd rule)."""
    x, y = p
    inside = False
    for (x1, y1), (x2, y2) in zip(line, line[1:]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            inside = not inside
    return inside


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=600) as r:
        raw = r.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == SOURCE_SHA, f"the layer changed: {got}"
    layer = json.loads(raw.decode("utf-8"))
    found = []
    for f in layer["features"]:
        g = f["geometry"]
        parts = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        for line in parts:
            if line[0] == line[-1] and goes_round(line, INSIDE):
                found.append(line)
    assert len(found) == 1, f"{len(found)} closed lines go round the point"
    gb = found[0]
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "gb.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["longitude_deg", "latitude_deg"])
        for lon, lat in gb:
            w.writerow([f"{lon:.6f}", f"{lat:.6f}"])
    lons = [p[0] for p in gb]
    lats = [p[1] for p in gb]
    cond = {
        "source": "Natural Earth, 1:10m physical vectors, Coastline, version 5.1.2, public domain",
        "url": URL,
        "source_sha256": SOURCE_SHA,
        "downloaded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
        "selection": "the one closed line of the layer that goes round 2.0 degrees West, 53.0 degrees North",
        "gb.csv": {"points": len(gb), "closed": True,
                   "longitude_deg": [min(lons), max(lons)], "latitude_deg": [min(lats), max(lats)]},
    }
    with open(os.path.join(OUT, "conditions.json"), "w") as f:
        json.dump(cond, f, indent=1)
        f.write("\n")
    return len(gb)


if __name__ == "__main__":
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    n = main()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"the coastline of Great Britain: {n} points")
