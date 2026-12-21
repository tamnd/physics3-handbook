"""Fetch the heights of a hill from the Shuttle Radar Topography Mission and write the extract of F3 Chapter 5.

The hill is Nui Ba Den (Black Lady Mountain) in Tay Ninh, Vietnam, a granite mountain that rises alone from a flat
plain, at 11.382 N, 106.170 E. Its SRTM height is 969 m; the plain round it lies at 10 to 40 m.

Source: NASA Shuttle Radar Topography Mission Global 1 arc second (SRTMGL1, version 3, NASA JPL 2013), as the skadi
tile N11E106 of the Terrain Tiles on AWS (https://registry.opendata.aws/terrain-tiles/), which serve the SRTM heights
with no login. A skadi tile is an SRTM .hgt file: 3601 x 3601 signed 16-bit big-endian heights in metres above the
EGM96 geoid, row 0 on the north edge (12 N) and column 0 on the west edge (106 E), with a step of 1 arcsecond. The
tile is 8.7 MB packed; the script keeps it in a cache outside the repository and checks its SHA-256.

The extract is the window of 241 x 241 heights round the top, rows 2094 to 2334 and columns 493 to 733 of the tile:
about 7.4 km from north to south and 7.3 km from west to east. The step is 1 arcsecond, 30.887 m from north to south
and 30.280 m from west to east at the middle of the window, for a round Earth of radius 6371.0 km. The script asserts
the height of the top (969 m at row 130, column 120 of the window) and that the window has no voids.

Run: python fetch.py  (standard library only). It writes extract/hill.csv; SHA256SUMS holds its checksum. The cache is
$XDG_CACHE_HOME/physics3/elevation-hill.
"""
import array
import gzip
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://elevation-tiles-prod.s3.amazonaws.com/skadi/N11/N11E106.hgt.gz"
TILE_SHA256 = "26be3f87329eb5795d2ce1c47aa2e37bf0fc834f9543b68a9088b6fa3ae79e3e"
N = 3601                       # samples along each side of a tile
LAT_N, LON_W = 12.0, 106.0     # the north and the west edge of the tile, in degrees
ROW0, COL0, SIZE = 2094, 493, 241
R_EARTH = 6371.0e3             # m, a round Earth
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "elevation-hill")
OUT = os.path.join(HERE, "extract", "hill.csv")


def tile() -> bytes:
    path = os.path.join(RAW, "N11E106.hgt.gz")
    if not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        with urllib.request.urlopen(URL, timeout=120) as r:
            data = r.read()
        with open(path, "wb") as fh:
            fh.write(data)
    with open(path, "rb") as fh:
        packed = fh.read()
    got = hashlib.sha256(packed).hexdigest()
    if got != TILE_SHA256:
        sys.exit(f"the tile has the SHA-256 {got}, not {TILE_SHA256}: the source has changed")
    return gzip.decompress(packed)


def main():
    raw = array.array("h")
    raw.frombytes(tile())
    if sys.byteorder == "little":
        raw.byteswap()
    assert len(raw) == N * N
    rows = [list(raw[(ROW0 + i) * N + COL0:(ROW0 + i) * N + COL0 + SIZE]) for i in range(SIZE)]
    assert all(v > -1000 for row in rows for v in row), "a void in the window"
    top = max(max(row) for row in rows)
    assert top == 969 and rows[130][120] == 969
    lat_n = LAT_N - ROW0 / 3600
    lon_w = LON_W + COL0 / 3600
    lat_mid = LAT_N - (ROW0 + (SIZE - 1) / 2) / 3600
    dy = R_EARTH * math.radians(1 / 3600)
    dx = dy * math.cos(math.radians(lat_mid))
    assert abs(dy - 30.887) < 5e-4 and abs(dx - 30.280) < 5e-4
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# SRTMGL1 heights in metres above the EGM96 geoid of Nui Ba Den, Tay Ninh, Vietnam (data/F3/elevation-hill).\n")
        fh.write(f"# Row 0 is the north edge, at {lat_n:.6f} N; column 0 is the west edge, at {lon_w:.6f} E.\n")
        fh.write(f"# The step is 1 arcsecond: {dy:.3f} m from north to south and {dx:.3f} m from west to east.\n")
        for row in rows:
            fh.write(",".join(str(v) for v in row) + "\n")
    with open(OUT, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as fh:
        fh.write(f"{digest}  extract/hill.csv\n")
    print(f"wrote {OUT}: {SIZE} x {SIZE} heights, top {top} m, sha256 {digest}")


if __name__ == "__main__":
    main()
