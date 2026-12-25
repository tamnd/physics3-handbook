"""Fetch the transmission spectrum of WASP-39 b measured with the NIRSpec PRISM of the James Webb Space Telescope
(rustamkulov2023), for A1 Chapter 13 (fig:exo-jwst).

Source, fetched on 2026-12-24:
   The Zenodo record "Products and Models for 'Early Release Science of the Exoplanet WASP-39b with JWST NIRSpec
   PRISM'", Z. Rustamkulov and others, 2022, doi:10.5281/zenodo.7388032 (CC BY 4.0), the data behind the figures of
   the paper. Its one file is https://zenodo.org/api/records/7388032/files/W39_PRISM_data.zip/content (284 909 288
   bytes, MD5 72b84bcb77a175b31f207751ca9e7e7e as the record gives it). Its SHA-256 is checked.

What the script does (needs h5py):
- It reads the member transit_spectra/FIREFLy_transit_spec.h5 of the zip (7016 bytes, SHA-256 checked): the spectrum
  of the FIREFLy reduction, one of the four reductions of the paper, in 207 bins from 0.53 to 5.34 micrometres. The
  file holds three arrays: wavelength (micrometres), transit_depth and transit_depth_uncertainty (as shares of the
  light, not percent).
- It writes them unchanged, at 7 significant digits, to extract/wasp39b-firefly.csv.

Run: python -I fetch.py [--raw ZIP]  (needs h5py). With --raw it reads a copy of the zip already on disk; otherwise
it downloads the zip into the cache $XDG_CACHE_HOME/physics3/wasp39b-jwst once.
"""
import hashlib
import io
import os
import socket
import sys
import urllib.request
import zipfile

import h5py

URL = "https://zenodo.org/api/records/7388032/files/W39_PRISM_data.zip/content"
NAME = "W39_PRISM_data.zip"
SHA_ZIP = "a344ead58c4046ec74a224854d12fa98ab59774c37257a88498556f8974b8750"
MEMBER = "transit_spectra/FIREFLy_transit_spec.h5"
SHA_MEMBER = "02fa509fc8cd81eaa8451a378a72cb3df7488cfcf5ea83c3b74c978f978d884c"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "wasp39b-jwst")
OUT = os.path.join(HERE, "extract", "wasp39b-firefly.csv")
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


def get(raw: str | None) -> str:
    path = raw
    if path is None:
        os.makedirs(RAW, exist_ok=True)
        path = os.path.join(RAW, NAME)
        if not os.path.exists(path):
            with urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=600) as r, \
                    open(path + ".part", "wb") as f:
                for block in iter(lambda: r.read(1 << 20), b""):
                    f.write(block)
            os.replace(path + ".part", path)
    got = sha256(path)
    if got != SHA_ZIP:
        raise SystemExit(f"{path}: SHA-256 {got}, expected {SHA_ZIP}")
    return path


def main() -> None:
    args = sys.argv[1:]
    raw = args[args.index("--raw") + 1] if "--raw" in args else None
    with zipfile.ZipFile(get(raw)) as z:
        data = z.read(MEMBER)
    got = hashlib.sha256(data).hexdigest()
    if got != SHA_MEMBER:
        raise SystemExit(f"{MEMBER}: SHA-256 {got}, expected {SHA_MEMBER}")
    with h5py.File(io.BytesIO(data), "r") as f:
        lam = f["wavelength"][...]
        dep = f["transit_depth"][...]
        err = f["transit_depth_uncertainty"][...]
    if not (len(lam) == len(dep) == len(err) == 207):
        raise SystemExit(f"{len(lam)} bins")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("# Rustamkulov et al. 2022, doi:10.5281/zenodo.7388032, CC BY 4.0; " + MEMBER + "\n")
        f.write("wavelength_um,depth,depth_err\n")
        for a, b, c in zip(lam, dep, err):
            f.write(f"{a:.7g},{b:.7g},{c:.7g}\n")
    print(f"{len(lam)} bins from {lam.min():.3f} to {lam.max():.3f} um; depth {dep.min():.5f} to {dep.max():.5f}")
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            sha, name = line.split()
            ok = sha256(os.path.join(HERE, name)) == sha
            print(f"{name}: {'OK' if ok else 'differs from SHA256SUMS'}")


if __name__ == "__main__":
    sys.exit(main())
