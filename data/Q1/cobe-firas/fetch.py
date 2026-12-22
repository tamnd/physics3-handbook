"""Fetch the spectrum of the cosmic microwave background measured by FIRAS on the COBE satellite.

Source: the file firas_monopole_spec_v1.txt of the Legacy Archive for Microwave Background Data Analysis (LAMBDA) of
NASA, https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_get.html. It is Table 4 of D. J. Fixsen, E. S. Cheng,
J. M. Gales, J. C. Mather, R. A. Shafer and E. L. Wright, "The Cosmic Microwave Background Spectrum from the Full
COBE FIRAS Data Set", Astrophys. J. 473, 576 (1996), with the spectrum written out as the sum of a blackbody at
2.725 K (the temperature of Fixsen and Mather, Astrophys. J. 581, 817 (2002)) and the residual of the table.
Fetched on 2026-12-22.

The extract has the 43 rows of the table: the frequency as a wavenumber (1/cm), the spectral radiance per unit
frequency (MJy/sr, 1 MJy/sr = 1e-20 W m^-2 Hz^-1 sr^-1), the residual from the blackbody and its one-sigma
uncertainty (kJy/sr), and the model of the light of the Galaxy at the Galactic poles that the analysis took away
(kJy/sr). The frequency in GHz is the wavenumber times c, 29.9792458 GHz per 1/cm.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/cobe-firas.
"""
import csv
import hashlib
import os
import urllib.request

URL = "https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cobe-firas")
OUT = os.path.join(HERE, "extract", "firas-monopole.csv")


def fetch() -> list[list[str]]:
    path = os.path.join(RAW, "firas_monopole_spec_v1.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = open(path, encoding="utf-8").read()
    assert "Table 4 of Fixsen et al. 1996" in text
    return [ln.split() for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = fetch()
    assert len(rows) == 43 and all(len(r) == 5 for r in rows), len(rows)
    assert rows[0][0] == "2.27" and rows[-1][0] == "21.33", (rows[0], rows[-1])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# COBE FIRAS monopole spectrum (Fixsen and others 1996, Table 4; NASA LAMBDA"
                " firas_monopole_spec_v1.txt), by data/Q1/cobe-firas/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["wavenumber_per_cm", "intensity_MJy_sr", "residual_kJy_sr", "sigma_kJy_sr", "galaxy_kJy_sr"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the file of LAMBDA")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/firas-monopole.csv\n")
    print(f"{len(rows)} frequencies, from {rows[0][0]} to {rows[-1][0]} per cm")


if __name__ == "__main__":
    main()
