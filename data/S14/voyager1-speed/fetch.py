"""Fetch the heliocentric positions and velocities of Voyager 1 from JPL Horizons and write the extract of S14
Chapter 6 (sec:inr-equilibrium): the distance from the Sun and the speed relative to the Sun, once a year.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api; documentation at https://ssd-api.jpl.nasa.gov/doc/horizons.html).
Fetched on 2026-12-22.

The query: the target Voyager 1 (spacecraft -31), the centre the Sun (500@10), geometric vectors in the ecliptic and
mean equinox of J2000 (ICRF), lengths in km and times in s, from 1990-01-01 to 2025-01-01 TDB, one calendar year
apart: 36 rows. Horizons names the trajectory "Voyager_1_ST+refit2022_m": a fit made in 2022 by R. Jacobson to the
tracking data of 1981 to 1992 (DE440), with the forces on the craft, extended to 2100. No two-way tracking of the
craft has been possible since 1992, so the rows after 1992 are the positions and velocities that this fit computes,
not new measurements.

The answer of Horizons has a header with the date of the request, so it changes from one fetch to the next. The script
keeps it in a cache outside the repository, rounds the numbers (positions to 1 km, velocities to 1e-6 km/s, 1 mm/s),
adds the distance r from the Sun in au and the speed in km/s, and writes extract/voyager1.csv. SHA256SUMS holds the
checksum of the extract. If a new fetch gives another checksum, the trajectory behind Horizons has changed, and the
script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/voyager1-speed.
"""
import csv
import hashlib
import math
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
QUERY = {"format": "text", "COMMAND": "'-31'", "OBJ_DATA": "'YES'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
         "CENTER": "'500@10'", "START_TIME": "'1990-01-01'", "STOP_TIME": "'2025-01-01'", "STEP_SIZE": "'1y'",
         "VEC_TABLE": "'2'", "REF_PLANE": "'ECLIPTIC'", "REF_SYSTEM": "'ICRF'", "OUT_UNITS": "'KM-S'",
         "CSV_FORMAT": "'YES'", "VEC_LABELS": "'NO'"}
AU_KM = 149597870.700          # the astronomical unit in km (IAU 2012, exact; constants.yaml: au)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "voyager1-speed")
OUT = os.path.join(HERE, "extract", "voyager1.csv")


def fetch() -> str:
    path = os.path.join(RAW, "horizons-voyager1.txt")
    if not os.path.exists(path):
        url = API + "?" + urllib.parse.urlencode(QUERY, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def main():
    os.makedirs(RAW, exist_ok=True)
    text = fetch()
    assert "Voyager 1 (spacecraft) (-31)" in text and "Center body name: Sun (10)" in text
    assert "Voyager_1_ST+refit2022_m" in text, "the trajectory of Horizons is not the refit of 2022"
    assert "Reference frame : Ecliptic of J2000.0" in text and "Output units    : KM-S" in text
    body = text.split("$$SOE")[1].split("$$EOE")[0]
    rows = []
    for ln in body.strip().splitlines():
        p = [s.strip() for s in ln.split(",")]
        jd, date = float(p[0]), p[1].replace("A.D. ", "").split()[0]
        x, y, z, vx, vy, vz = (float(s) for s in p[2:8])
        x, y, z = (round(a) for a in (x, y, z))
        vx, vy, vz = (round(a, 6) for a in (vx, vy, vz))
        r = math.sqrt(x * x + y * y + z * z) / AU_KM
        v = math.sqrt(vx * vx + vy * vy + vz * vz)
        rows.append((f"{jd:.1f}", date, x, y, z, f"{vx:.6f}", f"{vy:.6f}", f"{vz:.6f}", f"{r:.3f}", f"{v:.3f}"))
    assert len(rows) == 36 and rows[0][1] == "1990-Jan-01" and rows[-1][1] == "2025-Jan-01", len(rows)
    rs = [float(row[8]) for row in rows]
    vs = [float(row[9]) for row in rows]
    assert 39 < rs[0] < 41 and 164 < rs[-1] < 166 and all(a < b for a, b in zip(rs, rs[1:]))
    assert 17.8 < vs[0] < 18.0 and 16.8 < vs[-1] < 17.0
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["jd_tdb", "date_tdb", "x_km", "y_km", "z_km", "vx_km_s", "vy_km_s", "vz_km_s", "r_au",
                    "speed_km_s"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the trajectory of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/voyager1.csv\n")
    print(f"{len(rows)} rows, r from {rs[0]:.3f} to {rs[-1]:.3f} au, speed from {vs[0]:.3f} to {vs[-1]:.3f} km/s")


if __name__ == "__main__":
    main()
