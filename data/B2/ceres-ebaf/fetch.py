"""Fetch the monthly radiative fluxes of CERES EBAF Edition 4.2 at the top of the air and at the surface, and write
the global means, the zonal means and the means over eleven regions (B2 Chapter 2, The Earth's energy balance).

Source, fetched on 2026-12-28:
   CERES EBAF (Energy Balanced and Filled) Edition 4.2 of NASA Langley Research Center, in the form of obs4MIPs
   (source_id CERES-EBAF-4-2, version v20240513), on the ESGF data node of Oak Ridge National Laboratory,
   https://esgf-node.ornl.gov/thredds/fileServer/user_pub_work/obs4MIPs/NASA-LaRC/CERES-EBAF-4-2/mon/<var>/gn/
   v20240513/<file>. Each file is a netCDF-4 (HDF5) file of monthly means on a grid of 1 degree, from March 2000
   to October 2023 at the top of the air and to September 2023 at the surface. The licence attribute of the files
   is CC BY 4.0. The SHA-256 of each file is the one that the ESGF index gives, and the script checks it.

The eight variables (W m-2, all positive):
   rsdt    sunlight coming in at the top of the air
   rsut    sunlight going out at the top of the air
   rsutcs  the same for clear skies (the clouds taken away by computation)
   rlut    infrared going out at the top of the air
   rsds    sunlight coming down at the surface
   rsus    sunlight going up from the surface
   rlds    infrared coming down at the surface
   rlus    infrared going up from the surface

What the script writes (needs numpy and h5py):
- extract/global-monthly.csv: the area mean over the whole Earth of each variable in each month. The weight of a
  band of latitude is the difference of the sines of its edges. Months after the end of a file are empty.
- extract/zonal-2001-2022.csv: the mean of each variable over each band of 1 degree of latitude and over the 264
  months from January 2001 to December 2022.
- extract/regions-2001-2022.csv: the means of rsdt, rsut, rsds and rsus over eleven boxes of latitude and
  longitude and over the same months. Each cell has the weight of the cosine of its latitude.
All values are written with two decimals.

Run: python -I fetch.py [--raw DIR]  (needs numpy and h5py). With --raw it reads the eight files from DIR;
otherwise it downloads them into the cache $XDG_CACHE_HOME/physics3/ceres-ebaf once.
"""
import hashlib
import os
import socket
import sys
import urllib.request

import h5py
import numpy as np

BASE = ("https://esgf-node.ornl.gov/thredds/fileServer/user_pub_work/obs4MIPs/NASA-LaRC/CERES-EBAF-4-2/mon/"
        "{v}/gn/v20240513/{v}_mon_CERES-EBAF-4-2_RSS_gn_200003-{end}.nc")
FILES = (
    ("rsdt", "202310", "80c23e9873ce4578b276a4ccdea6d69bab0817dffa0d79ed165a25db8dbf0b09"),
    ("rsut", "202310", "089e708aa6d4619c9201632511664580e38097edb202e6677c8200fa6e485b3b"),
    ("rsutcs", "202310", "e332533c9ad02bf7c2880e63c1e68f1b148d768ff8a69b1dd0befe062202830f"),
    ("rlut", "202310", "24c1624caea3f15b79d76894f90ac58073f6df97948bd8199dde177d6942345a"),
    ("rsds", "202309", "f8b2043cf732c69eb90e81739822532b67a8c1eeaea13e8364de64331eed934a"),
    ("rsus", "202309", "89a925e2183e50bded51f21dbe7f630abf7b95ad816e3b6992756e0bb4ccb72a"),
    ("rlds", "202309", "47e75273f196aae01e93d4ac1c639bb8f18f0426eac7cc4a058ab7dff9b92e86"),
    ("rlus", "202309", "b2cd17136bb439ffbbe3f28e170bdd52988e0cf2c4bf4ec3b22023a5590f7749"),
)
# name, south, north, west, east (degrees; a box with west > east crosses the line of 0 degrees of longitude)
REGIONS = (
    ("Antarctic plateau", -90, -80, 0, 360),
    ("Greenland ice sheet", 70, 78, -45, -35),
    ("Arctic Ocean", 82, 90, 0, 360),
    ("Sahara", 18, 28, -5, 25),
    ("Australian desert", -30, -20, 120, 140),
    ("Sahel", 10, 15, 0, 20),
    ("Siberian forest", 55, 65, 90, 120),
    ("Amazon forest", -10, 0, -70, -55),
    ("North Vietnam", 20, 23, 103, 106),
    ("Tropical Pacific", -10, 10, 180, 220),
    ("Southeast Pacific", -30, -10, -90, -75),
)
FIRST, LAST = (2001, 1), (2022, 12)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ceres-ebaf")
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


def get(v: str, end: str, sha: str, raw: str | None) -> str:
    url = BASE.format(v=v, end=end)
    name = url.rsplit("/", 1)[1]
    folder = raw or RAW
    path = os.path.join(folder, name)
    if raw is None and not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r, \
                open(path + ".part", "wb") as f:
            for block in iter(lambda: r.read(1 << 20), b""):
                f.write(block)
        os.replace(path + ".part", path)
    got = sha256(path)
    if got != sha:
        raise SystemExit(f"{path}: SHA-256 {got}, expected {sha}")
    return path


def index(year: int, month: int) -> int:
    """The index of a month in the files, which start in March 2000."""
    return (year - 2000) * 12 + month - 3


def main() -> None:
    args = sys.argv[1:]
    raw = args[args.index("--raw") + 1] if "--raw" in args else None
    data, lat, lon, wband = {}, None, None, None
    for v, end, sha in FILES:
        with h5py.File(get(v, end, sha, raw), "r") as f:
            data[v] = f[v][...].astype(float)
            if lat is None:
                lat = f["lat"][...]
                lon = f["lon"][...]
                edges = f["lat_bnds"][...]
                wband = np.sin(np.radians(edges[:, 1])) - np.sin(np.radians(edges[:, 0]))
                wband = wband / wband.sum()
    names = [v for v, _, _ in FILES]
    nmon = max(a.shape[0] for a in data.values())
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "global-monthly.csv"), "w") as f:
        f.write("# CERES EBAF Ed4.2 (obs4MIPs v20240513), NASA LaRC, CC BY 4.0; global area means, W m-2\n")
        f.write("year,month," + ",".join(names) + "\n")
        glob = {v: (a.mean(axis=2) * wband).sum(axis=1) for v, a in data.items()}
        for i in range(nmon):
            y, m = 2000 + (i + 2) // 12, (i + 2) % 12 + 1
            row = [f"{glob[v][i]:.2f}" if i < len(glob[v]) else "" for v in names]
            f.write(f"{y},{m}," + ",".join(row) + "\n")
    s = slice(index(*FIRST), index(*LAST) + 1)
    clim = {v: a[s].mean(axis=0) for v, a in data.items()}
    with open(os.path.join(HERE, "extract", "zonal-2001-2022.csv"), "w") as f:
        f.write("# CERES EBAF Ed4.2 (obs4MIPs v20240513), NASA LaRC, CC BY 4.0; zonal means 2001-2022, W m-2\n")
        f.write("lat," + ",".join(names) + "\n")
        for j, la in enumerate(lat):
            f.write(f"{la:.1f}," + ",".join(f"{clim[v][j].mean():.2f}" for v in names) + "\n")
    wcell = np.cos(np.radians(lat))
    with open(os.path.join(HERE, "extract", "regions-2001-2022.csv"), "w") as f:
        f.write("# CERES EBAF Ed4.2 (obs4MIPs v20240513), NASA LaRC, CC BY 4.0; region means 2001-2022, W m-2\n")
        f.write("region,south,north,west,east,rsdt,rsut,rsds,rsus\n")
        for name, south, north, west, east in REGIONS:
            mlat = (lat > south) & (lat < north)
            w, e = west % 360, east % 360
            mlon = (lon > w) & (lon < e) if w < e else (lon > w) | (lon < e)
            ww = np.repeat(wcell[mlat][:, None], mlon.sum(), axis=1)
            vals = [(clim[v][np.ix_(mlat, mlon)] * ww).sum() / ww.sum() for v in ("rsdt", "rsut", "rsds", "rsus")]
            f.write(f"{name},{south},{north},{west},{east}," + ",".join(f"{x:.2f}" for x in vals) + "\n")
            print(f"{name:20s} surface albedo {vals[3] / vals[2]:.3f}  top albedo {vals[1] / vals[0]:.3f}")
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            sha, name = line.split()
            ok = sha256(os.path.join(HERE, name)) == sha
            print(f"{name}: {'OK' if ok else 'differs from SHA256SUMS'}")


if __name__ == "__main__":
    sys.exit(main())
