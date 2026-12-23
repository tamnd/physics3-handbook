"""Fetch the heliocentric positions and velocities of Mars from JPL Horizons and write the extract of lab:mars-orbit.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api), with the planetary ephemeris DE441 [Park et al. 2021]. Fetched on
2026-12-18.

The query: the target Mars (499), the centre the Sun (500@10), vectors in the ecliptic and mean equinox of J2000
(ICRF), lengths in au and times in days, from 2019-01-01 to 2025-01-01 TDB every 5 days: 439 rows, a little more
than three orbits of Mars.

The answer of Horizons has a header with the date of the request, so it changes from one fetch to the next. The script
keeps it in a cache outside the repository, rounds the numbers (positions to 1e-9 au, about 0.15 km; velocities to
1e-11 au/day) and writes extract/mars.csv. SHA256SUMS holds the checksum of the extract. If a new fetch gives another
checksum, the ephemeris behind Horizons has changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/horizons-mars.
"""
import csv
import hashlib
import math
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
QUERY = {"format": "text", "COMMAND": "'499'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
         "CENTER": "'500@10'", "START_TIME": "'2019-01-01'", "STOP_TIME": "'2025-01-01'", "STEP_SIZE": "'5d'",
         "VEC_TABLE": "'2'", "REF_PLANE": "'ECLIPTIC'", "REF_SYSTEM": "'ICRF'", "OUT_UNITS": "'AU-D'",
         "CSV_FORMAT": "'YES'", "VEC_LABELS": "'NO'"}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "horizons-mars")
OUT = os.path.join(HERE, "extract", "mars.csv")


def fetch() -> str:
    path = os.path.join(RAW, "horizons-mars.txt")
    if not os.path.exists(path):
        url = API + "?" + urllib.parse.urlencode(QUERY, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def main():
    os.makedirs(RAW, exist_ok=True)
    text = fetch()
    assert "DE441" in text, "the answer does not name the ephemeris DE441"
    body = text.split("$$SOE")[1].split("$$EOE")[0]
    rows = []
    for ln in body.strip().splitlines():
        p = [s.strip() for s in ln.split(",")]
        jd, date = float(p[0]), p[1].replace("A.D. ", "").split()[0]
        x, y, z, vx, vy, vz = (float(s) for s in p[2:8])
        rows.append((f"{jd:.1f}", date, f"{x:.9f}", f"{y:.9f}", f"{z:.9f}", f"{vx:.11f}", f"{vy:.11f}", f"{vz:.11f}"))
    assert len(rows) == 439, len(rows)
    r = [math.sqrt(float(a) ** 2 + float(b) ** 2 + float(c) ** 2) for _, _, a, b, c, *_ in rows]
    assert 1.38 < min(r) < 1.39 and 1.66 < max(r) < 1.67
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["jd_tdb", "date_tdb", "x_au", "y_au", "z_au", "vx_au_d", "vy_au_d", "vz_au_d"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the ephemeris of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/mars.csv\n")
    print(f"{len(rows)} rows, r from {min(r):.4f} to {max(r):.4f} au")


if __name__ == "__main__":
    main()
