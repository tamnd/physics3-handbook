"""Fetch the catalogue of the galaxies in and around the Local Group of McConnachie (2012), for the map of the Local
Group in A1 Chapter 11.

Source, fetched on 2026-12-23: VizieR J/AJ/144/4/catalog (the CfA mirror first, then CDS), "Catalog of the observed
properties of dwarf galaxies in and around the Local Group (tables 1--5 of paper)", A. W. McConnachie, "The observed
properties of dwarf galaxies in and around the Local Group", The Astronomical Journal 144, 4 (2012). Query:
  -source=J/AJ/144/4/catalog&-out=SubG,n_Name,Name,MType,GLON,GLAT,D,E_D,e_D,HRV,VMag,R2,Mass&-out.max=999

The extract keeps all rows and these columns. The Milky Way itself has no position or distance in the catalogue
(its row gives the place of Sgr A*); the map puts it at the Galactic centre, 8 kpc from the Sun (a round value; the
catalogue gives no distance to the centre).

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/local-group)
"""
import csv
import hashlib
import os
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "local-group")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
OUT = "SubG,n_Name,Name,MType,GLON,GLAT,D,E_D,e_D,HRV,VMag,R2,Mass"
QUERY = f"-source=J/AJ/144/4/catalog&-out={OUT}&-out.max=999"
COLS = ["subgroup", "assoc", "name", "type", "glon_deg", "glat_deg", "d_kpc", "d_err_plus_kpc", "d_err_minus_kpc",
        "hrv_km_s", "abs_v_mag", "r_half_pc", "mass_star_1e6_msun"]

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 3:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    path = os.path.join(RAW, "mcconnachie2012.tsv")
    if not os.path.exists(path):
        for base in VIZIER:
            try:
                data = download(base + "?" + QUERY)
                break
            except OSError:
                continue
        else:
            sys.exit("no answer from VizieR")
        with open(path, "wb") as f:
            f.write(data)
    lines = [ln for ln in open(path, encoding="utf-8").read().splitlines() if ln and not ln.startswith("#")]
    head = [h.strip() for h in lines[0].split("\t")]
    if head != OUT.split(","):
        sys.exit(f"unexpected columns {head}")
    rows = []
    for ln in lines[3:]:
        p = [v.strip() for v in ln.split("\t")]
        if len(p) == len(head):
            rows.append(p)
    names = [r[2] for r in rows]
    for must in ["The Galaxy", "Andromeda", "Triangulum", "LMC", "SMC"]:
        if must not in names:
            sys.exit(f"{must} is not in the catalogue")
    name = "local-group.csv"
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write("# McConnachie (2012), AJ 144, 4, VizieR J/AJ/144/4/catalog; d = heliocentric distance, hrv = "
                 "heliocentric radial velocity, r_half = half-light radius, mass_star = stellar mass\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(COLS)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")
    for r in rows:
        if r[2] in ("Andromeda", "Triangulum", "LMC", "SMC"):
            print("  " + ", ".join(f"{c}={v}" for c, v in zip(COLS, r)))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n"
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as fh:
            fh.write(new)


if __name__ == "__main__":
    main()
