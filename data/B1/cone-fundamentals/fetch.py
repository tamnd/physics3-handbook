"""Fetch the CIE 2006 cone fundamentals for a 2 degree field and check the copy in extract/.

Source: CIE 2006 LMS cone fundamentals for 2 degree field size in terms of energy, International Commission on
Illumination (CIE), Vienna, DOI 10.25039/CIE.DS.tijidesg, from Table 6.7 of CIE 170-1:2006, Fundamental chromaticity
diagram with physiological axes, Part 1. Fetched on 2026-12-24 from
https://files.cie.co.at/Publications-datasets/CIE_lms_cf_2deg.csv.

The file has 89 rows and no header: the wavelength in nanometres, from 390 to 830 in steps of 5, and the
sensitivities of the long (L), middle (M) and short (S) wavelength cones to equal energy at each wavelength. Each
column has its largest value 1. The S column is NaN above 615 nm, where the S cones do not respond. The functions are
those of Stockman and Sharpe (2000). The extract is the file itself, byte for byte, under its own licence
(LICENSE.md). The script downloads the file and its metadata, checks the SHA-256 that the metadata give, the sums of
the columns and the sample row of the metadata, and checks that the copy in extract/ is the same file.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/cone-fundamentals.
"""
import hashlib
import json
import math
import os
import urllib.request

URL = "https://files.cie.co.at/Publications-datasets/CIE_lms_cf_2deg.csv"
META = "https://files.cie.co.at/Publications-datasets/CIE_lms_cf_2deg.csv_metadata.json"
SHA256 = "f48160edf11c1a121aaaf41d4c3b7513385bfc9c60d726b88e735519f6d37b1f"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cone-fundamentals")
OUT = os.path.join(HERE, "extract", "CIE_lms_cf_2deg.csv")


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        return f.read()


def main():
    os.makedirs(RAW, exist_ok=True)
    data = get(URL, "CIE_lms_cf_2deg.csv")
    meta = json.loads(get(META, "CIE_lms_cf_2deg.csv_metadata.json"))
    assert meta["rightsList"][0]["rightsIdentifier"] == "CC BY-SA 4.0"
    sums = {c["hashMethod"]: c["checksum"] for c in meta["checksums"]}
    assert hashlib.sha256(data).hexdigest() == sums["sha256"] == SHA256
    rows = [ln.split(",") for ln in data.decode("ascii").split()]
    assert len(rows) == 89 and rows[0][0] == "390" and rows[-1][0] == "830"
    lam = [int(r[0]) for r in rows]
    cols = [[float(r[i]) for r in rows] for i in (1, 2, 3)]
    assert lam == list(range(390, 831, 5))
    for check in meta["datatableInfo"]["validations"]:
        if check["validationType"] == "sumOfColumns":
            want = json.loads(check["validationValue"])
            assert sum(lam) == want[0]
            for c, s in zip(cols, want[1:]):
                assert abs(sum(v for v in c if not math.isnan(v)) - s) < 1e-9
        elif check["validationType"] == "sampleRow":
            assert ",".join(rows[int(check["validationParameter"]) - 1]) == check["validationValue"]
    with open(OUT, "rb") as f:
        assert f.read() == data, "extract/CIE_lms_cf_2deg.csv differs from the CIE file"
    print("ok: 89 rows, sha256", SHA256)


if __name__ == "__main__":
    main()
