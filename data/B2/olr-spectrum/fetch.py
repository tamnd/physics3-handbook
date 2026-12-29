"""Fetch one infrared spectrum of the Earth measured from space, and write it with its brightness temperatures
(B2 Chapter 3, The greenhouse effect).

Source, fetched on 2026-12-29:
   The Cross-track Infrared Sounder (CrIS) on the satellite NOAA-20 (JPSS-1) measures the infrared that leaves the
   top of the air, from 650 to 2550 cm-1, in three bands. NOAA/NESDIS makes its Sensor Data Records (SDR, level 1B,
   calibrated radiances, full spectral resolution) and their geolocation open on the NOAA Open Data Dissemination
   bucket of Amazon Web Services, https://noaa-nesdis-n20-pds.s3.amazonaws.com/, with no login. The script takes
   one granule of 32 seconds, on 15 April 2025 from 05:28:50 to 05:29:20 UTC, over the South China Sea, about
   13:20 local solar time:
      CrIS-FS-SDR/2025/04/15/SCRIF_j01_d20250415_t0528509_e0529207_b38376_c20250415060317961000_oeac_ops.h5
      CrIS-SDR-GEO/2025/04/15/GCRSO_j01_d20250415_t0528509_e0529207_b38376_c20250415060318288000_oeac_ops.h5
   The SHA-256 of each file was computed on the download and the script checks it.

The granule holds 4 scans of 30 fields of regard, each of 9 fields of view (FOV), 1080 spectra in all. Each band has
two guard channels at each end, on a grid of 0.625 cm-1:
   LW  717 channels from 648.75 to 1096.25 cm-1, the guard channels removed: 650 to 1095 cm-1
   MW  869 channels from 1208.75 to 1751.25 cm-1, the guard channels removed: 1210 to 1750 cm-1
   SW  637 channels from 2153.75 to 2551.25 cm-1, the guard channels removed: 2155 to 2550 cm-1
The radiances are in mW m-2 sr-1 (cm-1)-1 and are not apodized.

What the script does (needs numpy and h5py):
- It picks the clearest FOV over the open sea west of the Philippines (latitude above 12.5 degrees north, longitude
  110.5 to 119.3 degrees east), with no flag set in QF3_CRISSDR for any band: the FOV with the highest mean
  brightness temperature from 895 to 905 cm-1, in the window, where a cloud would make the spectrum colder.
- It applies the Hamming apodization (weights 0.23, 0.54, 0.23 on neighbouring channels), which removes the
  ringing of the unapodized spectrum, and then drops the guard channels.
- It writes extract/cris-n20-2025-04-15.csv: band, wavenumber (cm-1), wavelength (micrometres), radiance
  (mW m-2 sr-1 (cm-1)-1, four decimals) and brightness temperature (K, two decimals). The brightness temperature is
  the temperature of the black body that gives the same radiance at that wavenumber (Planck's law, with the SI
  values of h, c and k).
The line of comment at the top gives the time, the place and the angles of the FOV.

Run: python -I fetch.py [--raw DIR]  (needs numpy and h5py). With --raw it reads the two files from DIR;
otherwise it downloads them into the cache $XDG_CACHE_HOME/physics3/olr-spectrum once.
"""
import hashlib
import os
import socket
import sys
import urllib.request

import h5py
import numpy as np

BASE = "https://noaa-nesdis-n20-pds.s3.amazonaws.com/"
SDR = ("CrIS-FS-SDR/2025/04/15/SCRIF_j01_d20250415_t0528509_e0529207_b38376_c20250415060317961000_oeac_ops.h5",
       "39b6541778cc526f40efd41a23957b90731d0f5d72dc0bee3a0defbc11251fdb")
GEO = ("CrIS-SDR-GEO/2025/04/15/GCRSO_j01_d20250415_t0528509_e0529207_b38376_c20250415060318288000_oeac_ops.h5",
       "cfc163bccb24e7e567882e4a14fad4a70f129242c8adb2cc75edd9c25abd9de0")
# band, first channel (cm-1) with the guard channels, number of channels
BANDS = (("LW", 648.75, 717), ("MW", 1208.75, 869), ("SW", 2153.75, 637))
STEP = 0.625
BOX = (12.5, 90.0, 110.5, 119.3)  # south, north, west, east (degrees)
H, C, K = 6.62607015e-34, 299792458.0, 1.380649e-23
C1 = 2 * H * C**2 * 1e8 * 1e3  # radiance in mW m-2 sr-1 (cm-1)-1 = C1 nu^3 / (exp(C2 nu / T) - 1), nu in cm-1
C2 = H * C / K * 100  # K cm
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "olr-spectrum")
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


def get(key: str, sha: str, raw: str | None) -> str:
    name = key.rsplit("/", 1)[1]
    path = os.path.join(raw or RAW, name)
    if raw is None and not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(BASE + key, headers=UA), timeout=600) as r, \
                open(path + ".part", "wb") as f:
            for block in iter(lambda: r.read(1 << 20), b""):
                f.write(block)
        os.replace(path + ".part", path)
    got = sha256(path)
    if got != sha:
        raise SystemExit(f"{path}: SHA-256 {got}, expected {sha}")
    return path


def brightness(nu, rad):
    return C2 * nu / np.log1p(C1 * nu**3 / rad)


def main() -> None:
    args = sys.argv[1:]
    raw = args[args.index("--raw") + 1] if "--raw" in args else None
    with h5py.File(get(*SDR, raw), "r") as f:
        g = f["All_Data/CrIS-FS-SDR_All"]
        rad = {b: g[f"ES_Real{b}"][...].astype(float) for b, _, _ in BANDS}
        qf = g["QF3_CRISSDR"][...]
    with h5py.File(get(*GEO, raw), "r") as f:
        g = f["All_Data/CrIS-SDR-GEO_All"]
        lat, lon = g["Latitude"][...], g["Longitude"][...]
        zen, sun = g["SatelliteZenithAngle"][...], g["SolarZenithAngle"][...]
    nu = {b: first + STEP * np.arange(n) for b, first, n in BANDS}
    win = (nu["LW"] >= 895) & (nu["LW"] <= 905)
    tb = brightness(nu["LW"][win], rad["LW"][..., win]).mean(axis=-1)
    south, north, west, east = BOX
    ok = (lat > south) & (lat < north) & (lon > west) & (lon < east) & (qf == 0).all(axis=-1)
    for b in rad:
        ok &= (rad[b] > 0).all(axis=-1) | (b == "SW")
    i, j, m = np.unravel_index(np.argmax(np.where(ok, tb, -1)), tb.shape)
    print(f"FOV scan {i} FOR {j} FOV {m + 1}: {lat[i, j, m]:.2f} N {lon[i, j, m]:.2f} E, "
          f"window {tb[i, j, m]:.2f} K, satellite zenith {zen[i, j, m]:.1f}, sun zenith {sun[i, j, m]:.1f}")
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "cris-n20-2025-04-15.csv"), "w") as f:
        f.write(f"# NOAA-20 CrIS FSR SDR (NOAA/NESDIS, open data), 2025-04-15 05:28:50-05:29:20 UTC, scan {i} "
                f"FOR {j} FOV {m + 1}, {lat[i, j, m]:.2f} N {lon[i, j, m]:.2f} E, satellite zenith "
                f"{zen[i, j, m]:.1f} deg, sun zenith {sun[i, j, m]:.1f} deg; Hamming apodized\n")
        f.write("band,wavenumber_cm-1,wavelength_um,radiance_mW_m-2_sr-1_cm,bt_K\n")
        for b, _, n in BANDS:
            r = rad[b][i, j, m]
            a = 0.23 * r[:-2] + 0.54 * r[1:-1] + 0.23 * r[2:]  # channels 1 .. n-2
            a, x = a[1:-1], nu[b][2:-2]  # drop the guard channels
            for v, y in zip(x, a):
                t = f"{brightness(v, y):.2f}" if y > 0 else ""
                f.write(f"{b},{v:.3f},{1e4 / v:.4f},{y:.4f},{t}\n")
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            sha, name = line.split()
            ok = sha256(os.path.join(HERE, name)) == sha
            print(f"{name}: {'OK' if ok else 'differs from SHA256SUMS'}")


if __name__ == "__main__":
    sys.exit(main())
