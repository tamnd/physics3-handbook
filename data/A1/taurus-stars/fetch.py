"""Fetch the bright stars of Taurus from the Yale Bright Star Catalogue, for the chart of the sky around the Crab
Nebula (the supernova of 1054) in A1 Chapter 9.

Source: The Bright Star Catalogue, 5th revised edition, by D. Hoffleit and W. H. Warren Jr. (1991), catalogue V/50
of the CDS, in the copy of the HEASARC of NASA (table bsc5p,
https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz), fetched on 2026-12-23; the same
file as data/A1/bright-stars, which keeps only the brightest stars of the whole sky and the fields of a lab, and so
lacks Zeta Tauri and the Pleiades. The file is checked by SHA-256.

The extract keeps every star of the catalogue of V magnitude 4.6 or brighter with right ascension 50 to 90 degrees
and declination +5 to +32 degrees (J2000): the stars of Taurus around Aldebaran, the Hyades, the Pleiades and the
two horns (Elnath and Zeta Tauri), with some stars of the constellations around. Each row has the number in the
catalogue (HR), the Bayer or Flamsteed name of the catalogue, a proper name where the chart uses one, the right
ascension and declination of J2000 in degrees, and the V magnitude. The names follow the IAU Working Group on
Star Names: Aldebaran (HR 1457), Elnath (HR 1791), Tianguan (HR 1910, Zeta Tauri) and Alcyone (HR 1165, Eta Tauri,
the brightest star of the Pleiades).

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/taurus-stars.
"""
import csv
import gzip
import hashlib
import os
import socket
import time
import urllib.request

URL = "https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz"
SHA = "122628cde2d8bedf7e16ddf5f888167ac58c04b5592d6155408ce297f3073931"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "taurus-stars")
OUT = os.path.join(HERE, "extract", "taurus-stars.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VMAX = 4.6
RA = (50.0, 90.0)
DEC = (5.0, 32.0)
NAMES = {"1457": "Aldebaran", "1791": "Elnath", "1910": "Tianguan", "1165": "Alcyone"}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def fetch() -> list[dict]:
    path = os.path.join(RAW, "heasarc_bsc5p.tdat.gz")
    if not os.path.exists(path):
        for attempt in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=300) as r:
                    data = r.read()
                break
            except OSError:
                if attempt == 4:
                    raise
            time.sleep(10 * (attempt + 1))
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    assert SHA is None or got == SHA, f"SHA-256 {got}, expected {SHA}"
    if SHA is None:
        print("SHA-256 of the catalogue:", got)
    text = gzip.decompress(data).decode("utf-8")
    head, body = text.split("<DATA>")
    fields = [ln.split("=", 1)[1].split() for ln in head.splitlines() if ln.startswith("line[1]")][0]
    rows = [dict(zip(fields, ln.split("|"))) for ln in body.split("<END>")[0].strip().splitlines()]
    assert len(rows) == 9110, len(rows)
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    stars = {r["hr"]: r for r in fetch()}
    keep = []
    for h, r in stars.items():
        if not r["vmag"] or float(r["vmag"]) > VMAX:
            continue
        ra, dec = float(r["ra"]), float(r["dec"])
        if RA[0] <= ra <= RA[1] and DEC[0] <= dec <= DEC[1]:
            keep.append((h, r["alt_name"].strip(), NAMES.get(h, ""), f"{ra:.4f}", f"{dec:.4f}",
                         f"{float(r['vmag']):.2f}"))
    keep.sort(key=lambda t: (float(t[5]), int(t[0])))
    assert all(h in {k[0] for k in keep} for h in NAMES), "a named star is missing"
    with open(OUT, "w", newline="") as f:
        f.write("# Bright Star Catalogue, 5th revised edition (Hoffleit and Warren 1991; HEASARC bsc5p),"
                f" by data/A1/taurus-stars/fetch.py; V <= {VMAX}, RA {RA[0]:g} to {RA[1]:g} deg, Dec {DEC[0]:+g} to"
                f" {DEC[1]:+g} deg, J2000\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["hr", "catalogue_name", "name", "ra_deg", "dec_deg", "vmag"])
        w.writerows(keep)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the catalogue")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/taurus-stars.csv\n")
    for k in keep:
        print(*k)
    print(f"{len(keep)} stars")


if __name__ == "__main__":
    main()
