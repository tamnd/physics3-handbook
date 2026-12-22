"""Fetch the extraterrestrial solar spectrum ASTM E-490-00 (air mass zero), and write its extract.

Source: the file e490_00a_amo.xls of the National Laboratory of the Rockies (until 2025 the National Renewable Energy
Laboratory, NREL), page "2000 ASTM Standard Extraterrestrial Spectrum Reference E-490-00",
https://www.nlr.gov/grid/solar-resource/spectra-astm-e490. Fetched on 2026-12-22; SHA-256 of the file
82d5de38f529fcd65d1648e397a1e2d1a8dfaff1e3e701ba5861ed4ab5bc1e7a. The spectrum is the standard ASTM E490-00a; it
joins measurements from satellites, the space shuttle, high-altitude aircraft and rockets and is scaled so that its
integral, the solar constant, is 1366.1 W/m^2 at the mean distance of the Earth from the Sun.

The extract has the 1697 rows of the sheet NewAM0, columns A and B: the wavelength in micrometres (0.1195 to 1000)
and the spectral irradiance in W m^-2 um^-1. The other columns of the sheet (an older spectrum of Wehrli) are left
out.

Run: python3 -I fetch.py           downloads the file to the cache, writes extract/e490.csv and SHA256SUMS; this
                                     needs the package xlrd to read the old Excel format
     python3 -I fetch.py --check   checks the extract against SHA256SUMS, with the standard library only
The cache is $XDG_CACHE_HOME/physics3/solar-am0.
"""
import hashlib
import os
import sys
import urllib.request

URL = "https://www.nlr.gov/media/docs/libraries/grid/e490_00a_amo.xls?sfvrsn=ce97914b_1"
RAW_SHA = "82d5de38f529fcd65d1648e397a1e2d1a8dfaff1e3e701ba5861ed4ab5bc1e7a"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "solar-am0")
OUT = os.path.join(HERE, "extract", "e490.csv")
HEAD = "# ASTM E-490-00 air mass zero solar spectrum (NREL/NLR e490_00a_amo.xls, sheet NewAM0), by data/Q1/solar-am0/fetch.py\n"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def text() -> str:
    import xlrd  # only needed to rebuild the extract
    path = os.path.join(RAW, "e490_00a_amo.xls")
    if not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    assert sha(open(path, "rb").read()) == RAW_SHA
    sheet = xlrd.open_workbook(path).sheet_by_name("NewAM0")
    assert sheet.cell_value(0, 0).startswith("Wavelength, microns")
    lines = [HEAD, "wavelength_um,irradiance_W_m2_um\n"]
    rows = 0
    for i in range(1, sheet.nrows):
        lam, e = sheet.cell_value(i, 0), sheet.cell_value(i, 1)
        if lam == "":
            continue
        lines.append(f"{lam:g},{e:g}\n")
        rows += 1
    assert rows == 1697
    return "".join(lines)


def check() -> int:
    sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
    data = open(OUT, "rb").read()
    rows = [ln.split(",") for ln in data.decode().splitlines()[2:]]
    lam = [float(r[0]) for r in rows]
    e = [float(r[1]) for r in rows]
    total = sum((lam[i + 1] - lam[i]) * (e[i + 1] + e[i]) / 2 for i in range(len(lam) - 1))
    ok = sums.get("extract/e490.csv") == sha(data) and len(rows) == 1697 and abs(total - 1366.1) < 1.0
    print("extract", "ok" if ok else "bad", f"rows {len(rows)}, integral {total:.1f} W/m^2")
    return 0 if ok else 1


def main() -> int:
    if "--check" in sys.argv:
        return check()
    t = text()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(t.encode())}  extract/e490.csv\n")
    return check()


if __name__ == "__main__":
    sys.exit(main())
