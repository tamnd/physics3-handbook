"""Fetch the heliocentric positions and velocities of the Earth-Moon barycentre from JPL Horizons and write the extract
of F3 Chapter 1.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api), with the planetary ephemeris DE441 [Park et al. 2021]. Fetched on
2026-12-21.

The query: the target the Earth-Moon barycentre (3), the centre the Sun (500@10), vectors in the ecliptic and mean
equinox of J2000 (ICRF), lengths in km and times in seconds, from 2025-01-01 to 2026-01-01 TDB every day: 366 rows, one
orbit. The book calls this point "the Earth". The centre of the Earth itself (399) goes round it once a month, 4671 km
away, and that wobble changes r x v of the Earth by 0.1 percent; r x v of the barycentre stays the same to 2e-5.

The answer of Horizons has a header with the date of the request, so it changes from one fetch to the next. The script
keeps it in a cache outside the repository, rounds the numbers (positions to 1 km, velocities to 1e-6 km/s, that is
1 mm/s) and writes extract/earth.csv. SHA256SUMS holds the checksum of the extract. If a new fetch gives another
checksum, the ephemeris behind Horizons has changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/horizons-earth.
"""
import csv
import hashlib
import math
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
QUERY = {"format": "text", "COMMAND": "'3'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
         "CENTER": "'500@10'", "START_TIME": "'2025-01-01'", "STOP_TIME": "'2026-01-01'", "STEP_SIZE": "'1d'",
         "VEC_TABLE": "'2'", "REF_PLANE": "'ECLIPTIC'", "REF_SYSTEM": "'ICRF'", "OUT_UNITS": "'KM-S'",
         "CSV_FORMAT": "'YES'", "VEC_LABELS": "'NO'"}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "horizons-earth")
OUT = os.path.join(HERE, "extract", "earth.csv")


def fetch() -> str:
    path = os.path.join(RAW, "horizons-emb.txt")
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
        rows.append((f"{jd:.1f}", date, f"{x:.0f}", f"{y:.0f}", f"{z:.0f}", f"{vx:.6f}", f"{vy:.6f}", f"{vz:.6f}"))
    assert len(rows) == 366, len(rows)
    r = [math.sqrt(float(a) ** 2 + float(b) ** 2 + float(c) ** 2) for _, _, a, b, c, *_ in rows]
    assert 1.470e8 < min(r) < 1.472e8 and 1.520e8 < max(r) < 1.522e8, (min(r), max(r))
    h = [float(a) * float(e) - float(b) * float(d) for _, _, a, b, _, d, e, _ in rows]   # z part of r x v, km^2/s
    assert (max(h) - min(h)) / (sum(h) / len(h)) < 3e-5
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["jd_tdb", "date_tdb", "x_km", "y_km", "z_km", "vx_km_s", "vy_km_s", "vz_km_s"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the ephemeris of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/earth.csv\n")
    print(f"{len(rows)} rows, r from {min(r):.6e} to {max(r):.6e} km,",
          f"(r x v)_z from {min(h):.6e} to {max(h):.6e} km^2/s")


if __name__ == "__main__":
    main()
