"""Fetch the surface temperature of the Moon near its equator against the local time, from the global cumulative
products of the Diviner Lunar Radiometer Experiment on the Lunar Reconnaissance Orbiter (B2 Chapter 2, Section 3).

Source, fetched on 2026-12-28:
   NASA Planetary Data System, Geosciences Node, data set LRO-L-DLRE-5-GCP-V1.0 (Diviner global cumulative
   products), producer J.-P. Williams (UCLA), files global_cumul_avg_cyl_00n10n_002.tab and
   global_cumul_avg_cyl_10s00s_002.tab of
   https://pds-geosciences.wustl.edu/lro/urn-nasa-pds-lro_diviner_derived1/data_derived_gcp/ (156 211 313 bytes
   each). They hold the mean of all nadir observations from 5 July 2009 to 1 April 2015 in bins of 0.5 degree of
   latitude and longitude and 0.25 hour of local time, between 0 and 10 degrees N and between 10 degrees S and 0.
   The script checks the SHA-256 of both files, as they were on the day of the fetch.

The table of each file has a header line and 1 382 400 rows of 11 columns: clon, clat (the middle of the bin,
degrees), ltim (the middle of the bin of local time, hours, 0 at midnight and 12 at noon), the brightness
temperatures t3 to t9 of the seven channels and tbol, the bolometric temperature (K). The value -9999 marks a bin
with no observation.

What the script does (needs numpy):
- It keeps the bins with |clat| < 5 degrees and a tbol above 0.
- For each of the 96 bins of local time it writes the mean tbol over the kept bins and their number, to
  extract/equator-diurnal.csv, with the mean at 0.1 K. All bins have the same weight: the cosine of the latitude
  changes by less than 0.4 percent inside 5 degrees of the equator.

Run: python -I fetch.py [--raw DIR]  (needs numpy). With --raw it reads the two files from DIR; otherwise it
downloads them into the cache $XDG_CACHE_HOME/physics3/diviner-equator once.
"""
import hashlib
import os
import socket
import sys
import urllib.request

import numpy as np

BASE = "https://pds-geosciences.wustl.edu/lro/urn-nasa-pds-lro_diviner_derived1/data_derived_gcp/"
FILES = (
    ("global_cumul_avg_cyl_00n10n_002.tab", "d333fc13b605beff4d977bd78299d3dd4c98905ea9008f69f4ee45073d7bedea"),
    ("global_cumul_avg_cyl_10s00s_002.tab", "b47dd7ee7fe90ade46e376b4aa62bf153e8a9f2aeecd3593a32f3a514d61d981"),
)
HALF_WIDTH = 5.0
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "diviner-equator")
OUT = os.path.join(HERE, "extract", "equator-diurnal.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def get(name: str, sha: str, raw: str | None) -> str:
    path = os.path.join(raw or RAW, name)
    if raw is None and not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(BASE + name, headers=UA), timeout=600) as r, \
                open(path + ".part", "wb") as f:
            for block in iter(lambda: r.read(1 << 20), b""):
                f.write(block)
        os.replace(path + ".part", path)
    got = sha256(path)
    if got != sha:
        raise SystemExit(f"{path}: SHA-256 {got}, expected {sha}")
    return path


def main() -> None:
    args = sys.argv[1:]
    raw = args[args.index("--raw") + 1] if "--raw" in args else None
    total = np.zeros(96)
    count = np.zeros(96, dtype=int)
    for name, sha in FILES:
        a = np.loadtxt(get(name, sha, raw), delimiter=",", skiprows=1, usecols=(1, 2, 10))
        keep = (np.abs(a[:, 0]) < HALF_WIDTH) & (a[:, 2] > 0)
        k = np.floor(a[keep, 1] / 0.25).astype(int)
        np.add.at(total, k, a[keep, 2])
        np.add.at(count, k, 1)
    if count.min() == 0:
        raise SystemExit("a bin of local time has no observation")
    mean = total / count
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("# Diviner LRO-L-DLRE-5-GCP-V1.0 (Williams et al. 2017), NASA PDS; |lat| < 5 deg, tbol in K\n")
        f.write("local_time_h,tbol_K,bins\n")
        for i in range(96):
            f.write(f"{(i + 0.5) * 0.25:.3f},{mean[i]:.1f},{count[i]}\n")
    t = np.round(mean, 1)
    print(f"max {t.max():.1f} K, min {t.min():.1f} K, mean {t.mean():.1f} K, "
          f"fourth root of the mean of T^4 {np.mean(t ** 4) ** 0.25:.1f} K")
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            sha, name = line.split()
            ok = sha256(os.path.join(HERE, name)) == sha
            print(f"{name}: {'OK' if ok else 'differs from SHA256SUMS'}")


if __name__ == "__main__":
    sys.exit(main())
