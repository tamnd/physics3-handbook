"""Keep a copy of the table of confirmed planets of the NASA Exoplanet Archive, for the census of A1 Chapter 13
(sec:exo-census, fig:exo-census-mass, fig:exo-census-radius, the moving figure exo-census and some exercises).

Source, read on 2026-12-23:
   The NASA Exoplanet Archive, operated by the California Institute of Technology under contract with NASA
   (R. L. Akeson et al., PASP 125, 989 (2013)), table pscomppars, "Planetary Systems Composite Parameters": one row
   for each confirmed planet, with the values of several papers put together. The table is read through the TAP
   service of the archive, https://exoplanetarchive.ipac.caltech.edu/TAP/sync, with the ADQL query QUERY below and
   format=csv.

The archive grows every week, so a new query gives a different table. The book keeps the copy of 2026-12-23 in
extract/, and SHA256SUMS holds the SHA-256 of that copy. The numbers of the text come from it.

What the script does (standard library only):
- With no argument, it checks the extract against SHA256SUMS and prints the counts that the text uses: the number of
  planets, the number found by each method, the number found by the end of 2000 and of 2010, and the planets found
  by the wobble before 2001 with periods under 10 days.
- With --raw FILE, it reads a CSV file of the archive made by QUERY, and writes the extract from it.
- With --refresh DIR, it runs QUERY again, keeps the answer as DIR/pscomppars.csv (DIR must be empty or new), and
  writes the extract from it. The SHA-256 then no longer matches, and the counts tell how the census has grown.
- The extract has the columns of QUERY, in the same order, with one row for each planet, sorted by the name of the
  planet. Each number is copied as the archive gives it, with the zeros at the end of its decimals cut off. An empty
  field means that the archive has no value.

Run: python -I fetch.py  [--raw FILE | --refresh DIR]
"""
import csv
import hashlib
import io
import os
import socket
import sys
import urllib.parse
import urllib.request

COLUMNS = ["pl_name", "hostname", "discoverymethod", "disc_year", "pl_orbper", "pl_orbsmax", "pl_rade", "pl_bmasse",
           "pl_bmassprov", "st_teff", "st_rad", "st_mass", "st_lum", "sy_dist", "pl_eqt"]
QUERY = "select " + ",".join(COLUMNS) + " from pscomppars"
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract", "pscomppars.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
TEXT = ("pl_name", "hostname", "discoverymethod", "pl_bmassprov")

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def trim(v: str) -> str:
    """Cut the zeros at the end of the decimals of a number: 3.5247500 -> 3.52475, 12.000 -> 12."""
    v = v.strip()
    if "." in v and "e" not in v.lower():
        v = v.rstrip("0").rstrip(".")
    return v


def write(raw: bytes) -> None:
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    if not rows or list(rows[0].keys()) != COLUMNS:
        raise SystemExit("the file does not have the columns of QUERY")
    names = [r["pl_name"] for r in rows]
    if len(set(names)) != len(names):
        raise SystemExit("a planet appears twice")
    for r in rows:
        for c in COLUMNS:
            if c not in TEXT and r[c].strip():
                float(r[c])  # every other field is a number
    rows.sort(key=lambda r: r["pl_name"])
    os.makedirs(os.path.dirname(EXTRACT), exist_ok=True)
    with open(EXTRACT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNS)
        for r in rows:
            w.writerow([r[c].strip() if c in TEXT else trim(r[c]) for c in COLUMNS])
    print(f"wrote {EXTRACT}: {len(rows)} planets")


def refresh(folder: str) -> None:
    os.makedirs(folder, exist_ok=True)
    if os.listdir(folder):
        raise SystemExit(f"{folder} is not empty")
    url = TAP + "?" + urllib.parse.urlencode({"query": QUERY, "format": "csv"})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
        raw = r.read()
    with open(os.path.join(folder, "pscomppars.csv"), "wb") as f:
        f.write(raw)
    print(f"{url}\n{len(raw)} bytes, SHA-256 {hashlib.sha256(raw).hexdigest()}")
    write(raw)


def check() -> None:
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            sha, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                got = hashlib.sha256(g.read()).hexdigest()
            print(f"{name}: {'OK' if got == sha else 'differs from SHA256SUMS'}")


def counts() -> None:
    with open(EXTRACT, newline="") as f:
        rows = list(csv.DictReader(f))
    print(f"{len(rows)} planets")
    methods: dict[str, int] = {}
    for r in rows:
        methods[r["discoverymethod"]] = methods.get(r["discoverymethod"], 0) + 1
    for m, n in sorted(methods.items(), key=lambda x: -x[1]):
        print(f"  {m}: {n}")
    year = [int(r["disc_year"]) for r in rows]
    print(f"found by the end of 2000: {sum(y <= 2000 for y in year)}; of 2010: {sum(y <= 2010 for y in year)}")
    rv = [r for r in rows if r["discoverymethod"] == "Radial Velocity" and int(r["disc_year"]) <= 2000]
    short = [r for r in rv if r["pl_orbper"] and float(r["pl_orbper"]) < 10]
    print(f"found by the wobble by the end of 2000: {len(rv)}, of them {len(short)} with periods under 10 days")
    prov: dict[str, int] = {}
    for r in rows:
        if r["pl_bmasse"]:
            prov[r["pl_bmassprov"]] = prov.get(r["pl_bmassprov"], 0) + 1
    print("the masses by their kind:", ", ".join(f"{k} {v}" for k, v in sorted(prov.items())))
    print(f"with a radius: {sum(bool(r['pl_rade']) for r in rows)}; with a period: {sum(bool(r['pl_orbper']) for r in rows)}")


def main() -> None:
    a = sys.argv[1:]
    if a[:1] == ["--raw"] and len(a) == 2:
        with open(a[1], "rb") as f:
            write(f.read())
    elif a[:1] == ["--refresh"] and len(a) == 2:
        refresh(a[1])
    elif a:
        raise SystemExit(__doc__)
    check()
    counts()


if __name__ == "__main__":
    main()
