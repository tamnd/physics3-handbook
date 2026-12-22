"""Fetch the apparent magnitudes of the Sun, the Moon, Venus, Jupiter and Pluto through 2027 from JPL Horizons, for the
ladder of magnitudes of A1 Chapter 4.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api), with the planetary ephemeris DE441 [Park et al. 2021]. Fetched on
2026-12-22.

The query, for each body: the centre of the Earth (500@399), observer tables of quantity 9 (the apparent visual
magnitude APmag and the surface brightness) from 2027-01-01 to 2028-01-01, every hour for the Moon and every day for
the others. Horizons computes APmag from a model of each body: for the Sun from its distance, for the Moon and the
planets from their distances and their phase angles. The magnitudes are V magnitudes.

The extract keeps, for each body, the least magnitude of 2027 (the brightest) with its date, the mean and the
largest magnitude. The answers of Horizons have a header with the date of the request, so they change from one fetch
to the next; the script keeps them in a cache outside the repository.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/horizons-magnitudes.
"""
import csv
import hashlib
import json
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
BODIES = [("Sun", "10", "1 d"), ("Moon", "301", "1 h"), ("Venus", "299", "1 d"), ("Jupiter", "599", "1 d"),
          ("Pluto", "999", "1 d")]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "horizons-magnitudes")
OUT = os.path.join(HERE, "extract", "magnitudes-2027.csv")


def query(name: str, cmd: str, step: str) -> list[tuple[str, float]]:
    path = os.path.join(RAW, f"{name}.json")
    if not os.path.exists(path):
        q = {"format": "json", "COMMAND": f"'{cmd}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'",
             "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'500@399'", "START_TIME": "'2027-01-01'",
             "STOP_TIME": "'2028-01-01'", "STEP_SIZE": f"'{step}'", "QUANTITIES": "'9'", "CSV_FORMAT": "'YES'"}
        req = urllib.request.Request(API + "?" + urllib.parse.urlencode(q),
                                     headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = json.load(open(path, encoding="utf-8"))["result"]
    head = [ln for ln in text.splitlines() if "APmag" in ln and "Date" in ln][0]
    i = [x.strip() for x in head.split(",")].index("APmag")
    body = text.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    out = [(ln.split(",")[0].strip(), float(ln.split(",")[i])) for ln in body]
    assert len(out) > 360, (name, len(out))
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = []
    for name, cmd, step in BODIES:
        vals = query(name, cmd, step)
        date, vmin = min(vals, key=lambda r: r[1])
        mags = [v for _, v in vals]
        rows.append((name, step, f"{vmin:.3f}", date, f"{sum(mags) / len(mags):.3f}", f"{max(mags):.3f}"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# JPL Horizons (DE441), geocentric apparent V magnitude (APmag) through 2027, by"
                " data/A1/horizons-magnitudes/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["body", "step", "mag_min", "date_min_ut", "mag_mean", "mag_max"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the answers of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/magnitudes-2027.csv\n")
    print(f"{len(rows)} bodies")


if __name__ == "__main__":
    main()
