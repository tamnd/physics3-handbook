"""Fetch a thin slice of the redshift survey of the Sloan Digital Sky Survey (SDSS) along the celestial equator,
for the figure of the cosmic web in A1 Chapter 11.

Source, fetched on 2026-12-23: the SQL search of SkyServer DR18,
https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch, with format=csv and the query QUERY below. It
takes the galaxies with a good spectroscopic redshift (class GALAXY, zWarning = 0, the primary spectrum of the
object) of the legacy survey of SDSS-I and II (survey = 'sdss'), in the strip -1.25 <= Dec <= 1.25 deg and
120 <= RA <= 250 deg, with 0.005 <= z <= 0.15. The strip is 2.5 degrees thick, so the plot of RA against z is
nearly a flat slice of space.

The extract has one row per galaxy: ra (deg, 3 decimals) and z (4 decimals), sorted by ra; the declination is
left out, since the plot does not use it. The rounding moves a galaxy by less than 2 arcsec and by less than
0.00005 in z.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/sdss-slice)
"""
import csv
import hashlib
import io
import os
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "sdss-slice")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
URL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
QUERY = ("SELECT ra, dec, z FROM SpecObj WHERE class = 'GALAXY' AND zWarning = 0 AND sciencePrimary = 1 "
         "AND survey = 'sdss' AND dec BETWEEN -1.25 AND 1.25 AND ra BETWEEN 120 AND 250 "
         "AND z BETWEEN 0.005 AND 0.15")

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 3:
                raise
        time.sleep(10 * (attempt + 1))
    raise OSError(url)


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    path = os.path.join(RAW, "slice.csv")
    if not os.path.exists(path):
        data = download(URL + "?" + urllib.parse.urlencode({"cmd": QUERY, "format": "csv"}))
        with open(path, "wb") as f:
            f.write(data)
    text = open(path, encoding="utf-8").read().splitlines()
    if not text or text[0].strip() != "#Table1" or text[1].strip() != "ra,dec,z":
        sys.exit("unexpected answer from SkyServer")
    rows = []
    for r in csv.reader(io.StringIO("\n".join(text[2:]))):
        if len(r) == 3:
            ra, dec, z = map(float, r)
            if not (120 <= ra <= 250 and -1.25 <= dec <= 1.25 and 0.005 <= z <= 0.15):
                sys.exit(f"a row outside the slice: {r}")
            rows.append((ra, dec, z))
    rows.sort()
    name = "sdss-slice.csv"
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write("# SDSS DR18 SkyServer, legacy galaxy redshifts, -1.25 <= dec <= 1.25 deg, 120 <= ra <= 250 deg, "
                 "0.005 <= z <= 0.15\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["ra", "z"])
        for ra, dec, z in rows:
            w.writerow([f"{ra:.3f}", f"{z:.4f}"])
    print(f"{name}: {len(rows)} galaxies, z from {min(r[2] for r in rows):.4f} to {max(r[2] for r in rows):.4f}")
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
