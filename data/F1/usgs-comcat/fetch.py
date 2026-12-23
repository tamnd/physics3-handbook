"""Fetch the earthquakes of magnitude 4.0 or more of the five years 2019 to 2023 from the USGS catalogue (F1 Chapter 9).

Source: the ANSS Comprehensive Earthquake Catalog (ComCat) of the U.S. Geological Survey, through its FDSN event web
service, https://earthquake.usgs.gov/fdsnws/event/1/ . The data of the USGS are in the public domain.

The script asks for each quarter of the years 2019 to 2023 (UTC) the events of type earthquake with a magnitude of
4.0 or more, anywhere on the Earth, and writes three files:

- extract/m5.csv: each earthquake of magnitude 5.0 or more: its time (UTC, to the second), latitude and longitude
  (degrees, to 0.01), depth (km, to 0.1), magnitude, type of magnitude and the ComCat id.
- extract/counts.csv: for each year and each magnitude from 4.0 up, in steps of 0.1, the number of earthquakes with
  that magnitude (the catalogue gives most magnitudes to 0.1; a magnitude with more digits is rounded to 0.1).
- extract/conditions.json: the query, the time of the download and the number of events of each query.

Run: python fetch.py           downloads the catalogue, writes the three files and SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""
import csv
import datetime
import hashlib
import io
import json
import os
import sys
import urllib.parse
import urllib.request

BASE = "https://earthquake.usgs.gov/fdsnws/event/1/query"
YEARS = range(2019, 2024)
MMIN = 4.0
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("m5.csv", "counts.csv", "conditions.json")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def query(start, end):
    q = {"format": "csv", "starttime": start, "endtime": end, "minmagnitude": f"{MMIN}",
         "eventtype": "earthquake", "orderby": "time-asc", "limit": "20000"}
    url = BASE + "?" + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=600) as r:
        text = r.read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    assert len(rows) < 20000, f"the query {start} to {end} reached the limit of the service"
    return url, rows


def tenths(mag):
    """The magnitude in tenths, rounded half up (4.45 -> 45), as an integer."""
    return int(float(mag) * 10 + 0.5 + 1e-9)


def main():
    events, log = {}, []
    for y in YEARS:
        for q in range(4):
            start = f"{y}-{3 * q + 1:02d}-01"
            end = f"{y + 1}-01-01" if q == 3 else f"{y}-{3 * q + 4:02d}-01"
            url, rows = query(start, end)
            log.append({"start": start, "end": end, "events": len(rows)})
            for r in rows:
                if r["mag"].strip() and r["type"] == "earthquake":
                    events[r["id"]] = r
    m5, counts = [], {}
    for r in events.values():
        t = r["time"][:19]
        k = tenths(r["mag"])
        if k < round(MMIN * 10):
            continue
        y = int(t[:4])
        counts[(y, k)] = counts.get((y, k), 0) + 1
        if k >= 50:
            m5.append((t, f"{float(r['latitude']):.2f}", f"{float(r['longitude']):.2f}",
                       f"{float(r['depth']):.1f}" if r["depth"].strip() else "", f"{k / 10:.1f}",
                       r["magType"], r["id"]))
    m5.sort()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "m5.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["time_utc", "latitude_deg", "longitude_deg", "depth_km", "magnitude", "magnitude_type", "id"])
        w.writerows(m5)
    kmax = max(k for _, k in counts)
    with open(os.path.join(OUT, "counts.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["magnitude"] + [str(y) for y in YEARS])
        for k in range(round(MMIN * 10), kmax + 1):
            w.writerow([f"{k / 10:.1f}"] + [str(counts.get((y, k), 0)) for y in YEARS])
    cond = {
        "source": "ANSS Comprehensive Earthquake Catalog (ComCat), U.S. Geological Survey, public domain",
        "service": BASE,
        "query": {"format": "csv", "minmagnitude": MMIN, "eventtype": "earthquake", "orderby": "time-asc",
                  "the time": "each quarter of 2019 to 2023, UTC"},
        "downloaded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
        "queries": log,
        "m5.csv": {"rows": len(m5), "magnitude": "the preferred magnitude of ComCat, rounded half up to 0.1",
                   "magnitude_type": "the type of that magnitude as ComCat gives it (mww, mwc, mwb, mb, ...)"},
        "counts.csv": {"rows": kmax - round(MMIN * 10) + 1,
                       "cells": "the number of earthquakes of the year with the magnitude of the row (to 0.1)"},
    }
    with open(os.path.join(OUT, "conditions.json"), "w") as f:
        json.dump(cond, f, indent=1)
        f.write("\n")
    return len(events), len(m5)


if __name__ == "__main__":
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    n, n5 = main()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{n} earthquakes of magnitude {MMIN} or more, {n5} of magnitude 5.0 or more")
