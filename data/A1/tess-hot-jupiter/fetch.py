"""Fetch the TESS light curve of the star HD 209458 in sector 56, for the lab of A1 Chapter 13 (lab:exo-tess-transit)
and the simulation sims/A1/transit.

Source, fetched on 2026-12-23:
   The light curve of the TESS Science Processing Operations Center (SPOC) for TIC 420814525 (HD 209458), sector 56,
   cadence 2 minutes, from the archive MAST of the Space Telescope Science Institute:
   https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/tess2022244194134-s0056-0000000420814525-0243-s_lc.fits
   A FITS file of 2 039 040 bytes. The file of a sector does not change once it is released, so the script checks
   its SHA-256.

What the script does (standard library only):
- Reads the FITS file in memory: the primary header, then the binary table LIGHTCURVE of the first extension. It
  runs no code from the file.
- Keeps the columns TIME (the barycentric Julian date less 2457000, called BTJD), PDCSAP_FLUX (the flux corrected by
  the TESS team for the drifts of the telescope, in electrons per second), PDCSAP_FLUX_ERR and QUALITY (a flag, 0 for
  good data).
- Writes extract/hd209458-s56.csv with one row for each time with a finite time and flux, flagged or not.
- Prints the number of rows, the rows with the flag 0, the time span and the median flux.

Run: python -I fetch.py  (the cache is $XDG_CACHE_HOME/physics3/tess-hot-jupiter)
"""
import hashlib
import math
import os
import socket
import statistics
import struct
import time
import urllib.request

NAME = "tess2022244194134-s0056-0000000420814525-0243-s_lc.fits"
URL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/" + NAME
SHA = "1b76b4a4b73e24954fa6e29a7e28a174685113ecdbad1bf10ef0e7b766ce99e9"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "tess-hot-jupiter")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
BLOCK = 2880
FORMS = {"D": ("d", 8), "E": ("f", 4), "J": ("i", 4), "I": ("h", 2), "B": ("B", 1), "K": ("q", 8)}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get() -> bytes:
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, NAME)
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
    assert got == SHA, f"{NAME}: SHA-256 {got}, expected {SHA}"
    return data


def header(data: bytes, pos: int):
    """The cards of the header that starts at pos, as a dict, and the position after its END block."""
    cards = {}
    while True:
        block = data[pos:pos + BLOCK]
        assert len(block) == BLOCK, "the file ends inside a header"
        pos += BLOCK
        for i in range(36):
            card = block[i * 80:(i + 1) * 80].decode("ascii")
            key = card[:8].strip()
            if key == "END":
                return cards, pos
            if card[8:10] == "= ":
                v = card[10:].strip()
                v = v.split("'")[1].strip() if v.startswith("'") else v.split("/")[0].strip()
                cards.setdefault(key, v)


def data_size(h) -> int:
    n = int(h.get("NAXIS", "0"))
    if n == 0:
        return 0
    size = abs(int(h["BITPIX"])) // 8
    for i in range(1, n + 1):
        size *= int(h[f"NAXIS{i}"])
    size += int(h.get("PCOUNT", "0"))
    return (size + BLOCK - 1) // BLOCK * BLOCK


def main():
    data = get()
    h0, pos = header(data, 0)
    pos += data_size(h0)
    h, pos = header(data, pos)
    assert h["XTENSION"] == "BINTABLE" and h["EXTNAME"] == "LIGHTCURVE", (h.get("XTENSION"), h.get("EXTNAME"))
    width, rows = int(h["NAXIS1"]), int(h["NAXIS2"])
    cols, off = {}, 0
    for i in range(1, int(h["TFIELDS"]) + 1):
        form = h[f"TFORM{i}"]
        rep, code = int(form[:-1] or 1), form[-1]
        cols[h[f"TTYPE{i}"]] = (off, code)
        off += rep * FORMS[code][1]
    assert off == width, (off, width)
    want = ["TIME", "PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "QUALITY"]
    out = []
    for r in range(rows):
        row = data[pos + r * width:pos + (r + 1) * width]
        v = [struct.unpack(">" + FORMS[cols[k][1]][0], row[cols[k][0]:cols[k][0] + FORMS[cols[k][1]][1]])[0]
             for k in want]
        if math.isfinite(v[0]) and math.isfinite(v[1]):
            out.append(v)
    assert h0["OBJECT"] == "TIC 420814525" and h0["SECTOR"] == "56", (h0.get("OBJECT"), h0.get("SECTOR"))
    os.makedirs(EXTRACT, exist_ok=True)
    path = os.path.join(EXTRACT, "hd209458-s56.csv")
    with open(path, "w") as f:
        f.write("time_btjd,pdcsap_flux,pdcsap_flux_err,quality\n")
        for t, fl, e, q in out:
            f.write(f"{t:.7f},{fl:.3f},{e:.3f},{q}\n")
    good = [v for v in out if v[3] == 0]
    print(f"{rows} times in the file; {len(out)} with a flux, {len(good)} of them with the flag 0")
    print(f"BTJD {out[0][0]:.4f} to {out[-1][0]:.4f}, {out[-1][0] - out[0][0]:.2f} days; "
          f"median flux {statistics.median(v[1] for v in good):.1f} e/s")
    new = f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/hd209458-s56.csv\n"
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
