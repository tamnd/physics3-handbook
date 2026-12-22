"""Fetch the CIE photopic luminous efficiency function V(lambda) and check the copy in extract/.

Source: CIE spectral luminous efficiency for photopic vision, International Commission on Illumination (CIE), Vienna
(2019), DOI 10.25039/CIE.DS.dktna2s3, from Table 1 of CIE 018:2019, The Basis of Physical Photometry, 3rd edition.
Fetched on 2026-12-22 from https://files.cie.co.at/Publications-datasets/CIE_sle_photopic.csv.

The file has 471 rows and no header: the wavelength in standard air in nanometres, from 360 to 830 in steps of 1, and
V(lambda), which is 1 at 555 nm. The extract is the file itself, byte for byte, under its own licence (LICENSE.md).
The script downloads the file and its metadata, checks the SHA-256 that the metadata give, the sums of the two columns
and the sample rows of the metadata, and checks that the copy in extract/ is the same file.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/cie-vlambda.
"""
import hashlib
import json
import os
import urllib.request

URL = "https://files.cie.co.at/Publications-datasets/CIE_sle_photopic.csv"
META = "https://files.cie.co.at/Publications-datasets/CIE_sle_photopic_metadata.json"
SHA256 = "ee5d5d17922ae645d4af52cacf6a50bdb9385749f9d2181ca312eb2b08febac2"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cie-vlambda")
OUT = os.path.join(HERE, "extract", "CIE_sle_photopic.csv")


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
    data = get(URL, "CIE_sle_photopic.csv")
    meta = json.loads(get(META, "CIE_sle_photopic_metadata.json"))
    sums = {c["hashMethod"]: c["checksum"] for c in meta["checksums"]}
    assert hashlib.sha256(data).hexdigest() == sums["sha256"] == SHA256
    rows = [ln.split(",") for ln in data.decode("ascii").split()]
    assert len(rows) == 471 and rows[0][0] == "360" and rows[-1][0] == "830"
    lam = [int(r[0]) for r in rows]
    v = [float(r[1]) for r in rows]
    assert lam == list(range(360, 831)) and v[555 - 360] == 1.0
    for check in meta["datatableInfo"]["validations"]:
        if check["validationType"] == "sumOfColumns":
            s0, s1 = json.loads(check["validationValue"])
            assert sum(lam) == s0 and abs(sum(v) - s1) < 1e-9
        elif check["validationType"] == "sampleRow":
            assert ",".join(rows[int(check["validationParameter"]) - 1]) == check["validationValue"]
    with open(OUT, "rb") as f:
        assert f.read() == data, "extract/CIE_sle_photopic.csv differs from the CIE file"
    print("ok: 471 rows, sha256", SHA256)


if __name__ == "__main__":
    main()
