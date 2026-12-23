"""Fetch the bright stars around the Andromeda Galaxy, and the places of M31, M32, NGC 205 and M33, for the finder
chart of the home observation of A1 Chapter 11.

Sources, fetched on 2026-12-23, through VizieR (the CfA mirror first, then CDS):
1. The Bright Star Catalogue, 5th revised edition (Hoffleit and Warren 1991), VizieR V/50/catalog: the stars of
   V < 4.6 within 28 degrees of the centre of M31, with their J2000 places in degrees (computed by VizieR). Query:
     -source=V/50/catalog&-out=HR,Name,Vmag&-out.add=_RAJ,_DEJ&-oc.form=d&Vmag=<4.6&-c=010.68+41.27&-c.rd=28
       &-out.max=999
2. The catalogue of McConnachie (2012), VizieR J/AJ/144/4/catalog: the J2000 places of Andromeda (M31), M32,
   NGC 205 and Triangulum (M33). Query:
     -source=J/AJ/144/4/catalog&-out=Name&-out.add=_RAJ,_DEJ&-oc.form=d&-out.max=999

The Name of the Bright Star Catalogue holds the Flamsteed number and the Bayer letter with the constellation, as
"21Alp And"; the extract keeps it as it stands.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/andromeda-field)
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
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "andromeda-field")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
Q_BSC = ("-source=V/50/catalog&-out=HR,Name,Vmag&-out.add=_RAJ,_DEJ&-oc.form=d&Vmag=%3C4.6&-c=010.68%2B41.27"
         "&-c.rd=28&-out.max=999")
Q_LG = "-source=J/AJ/144/4/catalog&-out=Name&-out.add=_RAJ,_DEJ&-oc.form=d&-out.max=999"
GALAXIES = {"Andromeda": "M31", "M32": "M32", "NGC 205": "NGC 205", "Triangulum": "M33"}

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


def table(query: str, name: str) -> list[list[str]]:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for base in VIZIER:
            try:
                data = download(base + "?" + query)
                break
            except OSError:
                continue
        else:
            sys.exit("no answer from VizieR")
        with open(path, "wb") as f:
            f.write(data)
    lines = [ln for ln in open(path, encoding="utf-8").read().splitlines() if ln and not ln.startswith("#")]
    out = [[v.strip() for v in ln.split("\t")] for ln in lines]
    return [out[0]] + [r for r in out[3:] if len(r) == len(out[0])]


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    bsc = table(Q_BSC, "bsc5.tsv")
    if bsc[0] != ["_RAJ2000", "_DEJ2000", "HR", "Name", "Vmag"]:
        sys.exit(f"unexpected columns {bsc[0]}")
    lg = table(Q_LG, "mcconnachie2012.tsv")
    if lg[0] != ["_RAJ2000", "_DEJ2000", "Name"]:
        sys.exit(f"unexpected columns {lg[0]}")
    rows = []
    for ra, dec, hr, name, v in bsc[1:]:
        rows.append(["star", hr, name, f"{float(ra):.4f}", f"{float(dec):.4f}", v])
    found = {}
    for ra, dec, name in lg[1:]:
        if name in GALAXIES:
            found[name] = ["galaxy", "", GALAXIES[name], f"{float(ra):.4f}", f"{float(dec):.4f}", ""]
    if set(found) != set(GALAXIES):
        sys.exit(f"galaxies not found: {set(GALAXIES) - set(found)}")
    rows += [found[n] for n in GALAXIES]
    name = "andromeda-field.csv"
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write("# Bright Star Catalogue 5th ed. (Hoffleit and Warren 1991, VizieR V/50), V < 4.6 within 28 deg of "
                 "M31, and four galaxies of McConnachie (2012, VizieR J/AJ/144/4); J2000, degrees\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["kind", "hr", "name", "ra_deg", "dec_deg", "vmag"])
        w.writerows(rows)
    print(f"{name}: {len(rows) - len(GALAXIES)} stars and {len(GALAXIES)} galaxies")
    for r in rows[-len(GALAXIES):]:
        print("  " + ", ".join(r))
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
