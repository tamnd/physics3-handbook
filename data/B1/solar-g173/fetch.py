"""Fetch the reference solar spectra ASTM G173-03, and write their extract.

Source: the file astmg173.zip of the National Laboratory of the Rockies (until 2025 the National Renewable Energy
Laboratory, NREL), page "Reference Air Mass 1.5 Spectra", https://www.nlr.gov/grid/solar-resource/spectra-am1.5.
Fetched on 2026-12-24; SHA-256 of the zip file de6ed831cd7426d9a7147d5c0a48b1e67a483cb7f8ecd6d3ae846848154a5657.
The zip holds one file, ASTMG173.csv, with the three spectra of the standard ASTM G173-03, computed with the model
SMARTS 2.9.2 of Gueymard: the spectrum above the air (column Etr), the spectrum on a surface tilted 37 degrees toward
the Sun under 1.5 air masses (Global tilt), and the direct beam with the light of a disc 2.5 degrees about the Sun
under the same air (Direct+circumsolar). The air is the US standard atmosphere of 1976 with 1.42 cm of water vapour
and a rural haze.

The extract keeps all 2002 rows, from 280 to 4000 nm, with the four columns of the file as they are, under new
names: wavelength_nm, etr_W_m2_nm, global_W_m2_nm and direct_W_m2_nm, each spectral irradiance in W m^-2 nm^-1.

Run: python3 -I fetch.py           downloads the zip to the cache, writes extract/g173.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS
Both use the standard library only. The cache is $XDG_CACHE_HOME/physics3/solar-g173.
"""
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

URL = "https://www.nlr.gov/media/docs/libraries/grid/zip/astmg173.zip?sfvrsn=1ef05e45_5"
RAW_SHA = "de6ed831cd7426d9a7147d5c0a48b1e67a483cb7f8ecd6d3ae846848154a5657"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "solar-g173")
OUT = os.path.join(HERE, "extract", "g173.csv")
HEAD = "# ASTM G173-03 reference solar spectra (NREL/NLR astmg173.zip, file ASTMG173.csv), by data/B1/solar-g173/fetch.py\n"
COLS = "wavelength_nm,etr_W_m2_nm,global_W_m2_nm,direct_W_m2_nm\n"
# The integrals in W/m^2 from 280 to 4000 nm, by the trapezoid rule.
TOTALS = (1347.9, 1000.4, 900.1)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def text() -> str:
    path = os.path.join(RAW, "astmg173.zip")
    if not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    raw = open(path, "rb").read()
    assert sha(raw) == RAW_SHA
    z = zipfile.ZipFile(io.BytesIO(raw))
    assert z.namelist() == ["ASTMG173.csv"]
    lines = z.read("ASTMG173.csv").decode("ascii").splitlines()
    assert lines[0].startswith("ASTM G173-03 Reference Spectra")
    assert lines[1].startswith("Wvlgth nm,Etr W*m-2*nm-1,Global tilt")
    out = [HEAD, COLS]
    for ln in lines[2:]:
        if ln.strip():
            assert len(ln.split(",")) == 4
            out.append(ln.strip() + "\n")
    assert len(out) == 2 + 2002
    return "".join(out)


def check() -> int:
    sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
    data = open(OUT, "rb").read()
    rows = [[float(x) for x in ln.split(",")] for ln in data.decode().splitlines()[2:]]
    totals = []
    for j in (1, 2, 3):
        totals.append(sum((rows[i + 1][0] - rows[i][0]) * (rows[i + 1][j] + rows[i][j]) / 2
                          for i in range(len(rows) - 1)))
    ok = (sums.get("extract/g173.csv") == sha(data) and len(rows) == 2002
          and all(abs(t - w) < 0.1 for t, w in zip(totals, TOTALS)))
    print("extract", "ok" if ok else "bad", f"rows {len(rows)}, integrals", " ".join(f"{t:.1f}" for t in totals))
    return 0 if ok else 1


def main() -> int:
    if "--check" in sys.argv:
        return check()
    t = text()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(t.encode())}  extract/g173.csv\n")
    return check()


if __name__ == "__main__":
    sys.exit(main())
