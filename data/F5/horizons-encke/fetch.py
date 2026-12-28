"""Fetch the positions and velocities of comet 2P/Encke, the Sun and the eight planets from JPL Horizons.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api). The planets come from the ephemeris DE441 [Park et al. 2021]. The comet
comes from the orbit solution of the JPL Small-Body Database that Horizons picks for the record "DES=2P; CAP;
NOFRAG", integrated by Horizons with the planets, the largest asteroids and the non-gravitational forces of the comet.
Fetched on 2026-12-28.

The query: ten targets, the comet 2P/Encke, the Sun (10), and the barycentres of the eight planets with their
moons (1 to 8; for the Earth, the barycentre of the Earth and the Moon), all from the barycentre of the Solar System
(500@0). Vectors in the ecliptic and mean equinox of J2000 (ICRF), lengths in au and times in days, from 2017-01-01
to 2027-01-01 TDB every 10 days: 366 rows for each target, about three orbits of the comet.

The header of the answer for the comet gives its non-gravitational parameters, which examples/F5/rk4 copies:
A1 = 8.711928501725e-11 au/day^2, A2 = 3.211550356355e-12 au/day^2, A3 = 0, with the function g(r) of the
parameters ALN = 0.1112620426, NM = 2.15, NN = 5.093, NK = 4.6142 and R0 = 2.808 au. The script checks them.

The answers of Horizons have a header with the date of the request, so they change from one fetch to the next. The
script keeps them in a cache outside the repository, rounds the numbers (positions to 1e-10 au, about 15 m;
velocities to 1e-12 au/day) and writes extract/vectors.csv, one row for each target and date. SHA256SUMS holds the
checksum of the extract. If a new fetch gives another checksum, the ephemeris behind Horizons or the orbit solution
of the comet has changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/horizons-encke.
"""
import csv
import hashlib
import math
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
TARGETS = [("encke", "'DES=2P; CAP; NOFRAG'"), ("sun", "'10'"), ("mercury", "'1'"), ("venus", "'2'"),
           ("earth", "'3'"), ("mars", "'4'"), ("jupiter", "'5'"), ("saturn", "'6'"), ("uranus", "'7'"),
           ("neptune", "'8'")]
NONGRAV = ["A1= 8.711928501725E-11", "A2= 3.211550356355E-12", "A3= 0.", "ALN=  .1112620426", "NK=  4.6142",
           "NM=  2.15", "NN=  5.093", "R0=  2.808"]
COMMON = {"format": "text", "OBJ_DATA": "'YES'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
          "CENTER": "'500@0'", "START_TIME": "'2017-01-01'", "STOP_TIME": "'2027-01-01'", "STEP_SIZE": "'10d'",
          "VEC_TABLE": "'2'", "REF_PLANE": "'ECLIPTIC'", "REF_SYSTEM": "'ICRF'", "OUT_UNITS": "'AU-D'",
          "CSV_FORMAT": "'YES'", "VEC_LABELS": "'NO'"}
ROWS = 366
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "horizons-encke")
OUT = os.path.join(HERE, "extract", "vectors.csv")


def fetch(name: str, command: str) -> str:
    path = os.path.join(RAW, f"{name}.txt")
    if not os.path.exists(path):
        query = dict(COMMON, COMMAND=command)
        url = API + "?" + urllib.parse.urlencode(query, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def rows_of(name: str, text: str) -> list:
    body = text.split("$$SOE")[1].split("$$EOE")[0]
    rows = []
    for ln in body.strip().splitlines():
        p = [s.strip() for s in ln.split(",")]
        jd, date = float(p[0]), p[1].replace("A.D. ", "").split()[0]
        x, y, z, vx, vy, vz = (float(s) for s in p[2:8])
        rows.append((f"{jd:.1f}", date, name, f"{x:.10f}", f"{y:.10f}", f"{z:.10f}",
                     f"{vx:.12f}", f"{vy:.12f}", f"{vz:.12f}"))
    assert len(rows) == ROWS, (name, len(rows))
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    table = {}
    for name, command in TARGETS:
        text = fetch(name, command)
        if name == "encke":
            assert "2P/Encke" in text, "the answer is not the record of 2P/Encke"
            for item in NONGRAV:
                assert item in text, f"the non-gravitational parameter {item} has changed"
        else:
            assert "DE441" in text, f"the answer for {name} does not name the ephemeris DE441"
        table[name] = rows_of(name, text)
    sun, comet = table["sun"], table["encke"]
    r = [math.dist([float(s) for s in c[3:6]], [float(s) for s in s0[3:6]]) for c, s0 in zip(comet, sun)]
    assert 0.33 < min(r) < 0.34 and 4.0 < max(r) < 4.2, (min(r), max(r))
    rows = [row for i in range(ROWS) for name, _ in TARGETS for row in [table[name][i]]]
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["jd_tdb", "date_tdb", "body", "x_au", "y_au", "z_au", "vx_au_d", "vy_au_d", "vz_au_d"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the ephemeris of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/vectors.csv\n")
    print(f"{len(rows)} rows, the comet from {min(r):.4f} to {max(r):.4f} au from the Sun")


if __name__ == "__main__":
    main()
