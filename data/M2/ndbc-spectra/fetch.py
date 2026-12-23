"""Fetch five days of wave spectra and wave directions at NDBC buoy 46086 and write the extract.

Source: NOAA National Data Buoy Center (NDBC), station 46086, San Clemente Basin, 27 nautical miles southeast of
San Clemente Island, California (32.504 N, 118.029 W, water depth 1862 m). The product is the historical spectral
wave density file of 2024 (swden), with one spectrum every 30 minutes and 47 frequency bands from 0.02 Hz to
0.485 Hz, in m^2/Hz, with times in UTC, and the historical file of the mean wave direction alpha1 of 2024 (swdir),
in degrees clockwise from true north, the direction from which the waves come. The files come from
https://www.ndbc.noaa.gov/data/historical/swden/46086w2024.txt.gz and
https://www.ndbc.noaa.gov/data/historical/swdir/46086d2024.txt.gz. Fetched on 2026-12-20.

Run: python fetch.py  (standard library only). It writes extract/spectra.csv (time in UTC, frequency in Hz,
spectral density in m^2/Hz) for 26 to 30 November 2024 and the bands up to 0.15 Hz, extract/direction.csv (time
in UTC, frequency in Hz, mean direction in degrees) for the same times and the bands from 0.04 Hz to 0.08 Hz of the
swell, and SHA256SUMS. The files of NDBC go to a cache outside the repository ($XDG_CACHE_HOME/physics3/ndbc-spectra).
"""
import gzip
import hashlib
import os
import urllib.request

STATION, YEAR = "46086", "2024"
NAME = f"{STATION}w{YEAR}.txt.gz"
NAME_DIR = f"{STATION}d{YEAR}.txt.gz"
URL = f"https://www.ndbc.noaa.gov/data/historical/swden/{NAME}"
URL_DIR = f"https://www.ndbc.noaa.gov/data/historical/swdir/{NAME_DIR}"
BEGIN, END = "2024-11-26", "2024-11-30"
FMAX = 0.15
DIR_BAND = (0.04, 0.08)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ndbc-spectra")
OUT = os.path.join(HERE, "extract")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get(name, url):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def read(raw):
    """The frequencies of the header and the rows (time, values) of the chosen days."""
    with gzip.open(raw, "rt") as f:
        lines = f.read().splitlines()
    head = lines[0].split()
    assert head[:5] == ["#YY", "MM", "DD", "hh", "mm"], head
    freqs = [float(x) for x in head[5:]]
    assert len(freqs) == 47, len(freqs)
    rows = []
    for ln in lines[1:]:
        p = ln.split()
        if not p or p[0].startswith("#"):
            continue
        day = f"{p[0]}-{p[1]}-{p[2]}"
        if BEGIN <= day <= END:
            vals = [float(x) for x in p[5:]]
            assert len(vals) == len(freqs), ln
            rows.append((f"{day}T{p[3]}:{p[4]}Z", vals))
    return freqs, rows


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    raw, raw_dir = get(NAME, URL), get(NAME_DIR, URL_DIR)
    freqs, rows = read(raw)
    assert len(rows) >= 5 * 48 - 4, len(rows)
    keep = [i for i, fr in enumerate(freqs) if fr <= FMAX + 1e-9]
    with open(os.path.join(OUT, "spectra.csv"), "w") as f:
        f.write("time_utc,freq_hz,density_m2_per_hz\n")
        for t, vals in rows:
            for i in keep:
                f.write(f"{t},{freqs[i]:.4f},{vals[i]:.2f}\n")
    freqs_dir, rows_dir = read(raw_dir)
    assert freqs_dir == freqs
    band = [i for i, fr in enumerate(freqs) if DIR_BAND[0] <= fr <= DIR_BAND[1]]
    with open(os.path.join(OUT, "direction.csv"), "w") as f:
        f.write("time_utc,freq_hz,direction_deg\n")
        for t, vals in rows_dir:
            for i in band:
                f.write(f"{t},{freqs[i]:.4f},{vals[i]:.0f}\n")
    print(f"{len(rows)} spectra from {rows[0][0]} to {rows[-1][0]}, {len(keep)} bands up to {FMAX} Hz; "
          f"{len(rows_dir)} rows of directions, {len(band)} bands")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for name in (NAME, NAME_DIR):
            f.write(f"{sha(os.path.join(RAW, name))}  raw/{name}\n")
        for name in ("spectra.csv", "direction.csv"):
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
