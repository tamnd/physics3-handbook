"""Fetch the semi-major axes and the eccentricities of the orbits of the eight planets, for the flux of the Sun at
each planet in A1 Chapter 4.

Source: "Approximate Positions of the Planets" of the Solar System Dynamics group of JPL
(https://ssd.jpl.nasa.gov/planets/approx_pos.html), from an article by E. M. Standish and J. G. Williams (1992).
Table 1 gives the mean Keplerian elements of J2000 that fit the ephemeris for the years 1800 to 2050. Fetched on
2026-12-22. The row of the Earth is the barycentre of the Earth and the Moon (EM Bary).

The extract keeps the name, the semi-major axis a in au and the eccentricity e at J2000, and adds the perihelion and
aphelion distances a(1 - e) and a(1 + e). The elements change slowly (the rates of Table 1, per century); the extract
leaves the rates out.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/planet-orbits.
"""
import csv
import hashlib
import os
import urllib.request

URL = "https://ssd.jpl.nasa.gov/planets/approx_pos.html"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "planet-orbits")
OUT = os.path.join(HERE, "extract", "planet-orbits.csv")
PLANETS = ["Mercury", "Venus", "EM Bary", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]


def table1() -> list[tuple[str, str, str]]:
    path = os.path.join(RAW, "approx_pos.html")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    html = open(path, encoding="utf-8").read()
    pre = html.split("<h4>Table 1</h4>", 1)[1].split("<pre>", 1)[1].split("</pre>", 1)[0]
    out = []
    for ln in pre.splitlines():
        for p in PLANETS:
            if ln.startswith(p + " ") and ln[len(p):].split()[0][0].isdigit():
                a, e = ln[len(p):].split()[:2]
                out.append(("Earth" if p == "EM Bary" else p, a, e))
    assert [r[0] for r in out] == ["Mercury", "Venus", "Earth"] + PLANETS[3:], out
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = []
    for name, a, e in table1():
        A, E = float(a), float(e)
        rows.append((name, a, e, f"{A * (1 - E):.6f}", f"{A * (1 + E):.6f}"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# JPL SSD, Approximate Positions of the Planets, Table 1 (Standish and Williams), J2000,"
                " by data/A1/planet-orbits/fetch.py; distances in au\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["planet", "a_au", "e", "perihelion_au", "aphelion_au"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the table")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/planet-orbits.csv\n")
    print(f"{len(rows)} planets")


if __name__ == "__main__":
    main()
