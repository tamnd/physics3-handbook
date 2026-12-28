"""Write the extract of the Hubble diagram of the DES 5-year supernovae, and check it.

Source: The DES SN Working Group, "DES Supernova 5YR Data Release", version 1.2, Zenodo record 12720778,
doi:10.5281/zenodo.12720778, the file DES-SN5YR-1.2.zip (1 534 568 826 bytes) at
https://zenodo.org/records/12720778, under CC BY 4.0, read on 2026-12-28. The Hubble diagram is the file
4_DISTANCES_COVMAT/DES-SN5YR_HD.csv of the zip: 1829 type Ia supernovae, 1635 from DES and 194 from the
low-redshift surveys CfA3, CfA4, CSP and Foundation, with the redshift and the distance modulus of each.

What the script does (standard library only):
- It downloads the zip into a new temporary folder, checks its size and SHA-256 sum, and deletes it at the end.
- extract/hd.csv is the Hubble diagram as it is in the zip, byte for byte: the columns CID, IDSURVEY, zCMB, zHD,
  zHEL, MU, MUERR_FINAL.
- extract/conditions.json gives the source and the counts by survey, and M70: the standardised peak magnitude
  mB_corr minus MU, read from the file DES-SN5YR_HD+MetaData.csv of the zip and averaged over its 1829 rows.
  It is the same for every supernova to 0.0001: the README of 4_DISTANCES_COVMAT defines MU as mB_corr minus one
  absolute magnitude, and says that the distances assume H0 = 70 km/s/Mpc. The release does not print M70.

The covariance of the moduli with the systematic uncertainties (STAT+SYS, 16 MB compressed) is not kept: the
chapters that use this extract use the uncertainty MUERR_FINAL of each supernova alone.

Run: python fetch.py               downloads the zip (1.5 GB, into a temporary folder), checks its SHA-256 sum
                                   and writes extract/ and SHA256SUMS
     python fetch.py --from FILE   does the same from a copy of the zip already on the disk
     python fetch.py --check       checks the extract against SHA256SUMS and its counts; needs no network
"""
import csv
import hashlib
import io
import json
import os
import shutil
import statistics
import sys
import tempfile
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("hd.csv", "conditions.json")
URL = "https://zenodo.org/api/records/12720778/files/DES-SN5YR-1.2.zip/content"
SHA = "fd8e4a5c84c044c4ca6032b308fcb74a314f37246975c3633411146164ec7dba"
SIZE = 1534568826
READ_ON = "2026-12-28"
HD = "4_DISTANCES_COVMAT/DES-SN5YR_HD.csv"
META = "4_DISTANCES_COVMAT/DES-SN5YR_HD+MetaData.csv"
SURVEYS = {"10": "DES", "5": "CSP", "61": "CFA1", "62": "CFA2", "63": "CFA3S", "64": "CFA3K",
           "65": "CFA4p2", "66": "CFA4p3", "150": "Foundation"}
ROWS = 1829


def fetch(path):
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as fh:
        shutil.copyfileobj(r, fh, 1 << 20)


def checked(path):
    h, n = hashlib.sha256(), 0
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
            n += len(block)
    assert n == SIZE and h.hexdigest() == SHA, "the file has changed: read the Zenodo record again"


def member(z, tail):
    names = [n for n in z.namelist() if n.endswith("/" + tail)]
    assert len(names) == 1, f"{tail}: {len(names)} members"
    return names[0], z.read(names[0])


def write(argv):
    tmp = tempfile.mkdtemp(prefix="des-sn5yr-")
    try:
        if "--from" in argv:
            path = argv[argv.index("--from") + 1]
        else:
            path = os.path.join(tmp, "DES-SN5YR-1.2.zip")
            fetch(path)
        checked(path)
        with zipfile.ZipFile(path) as z:
            hd_name, hd = member(z, HD)
            meta_name, meta = member(z, META)
    finally:
        shutil.rmtree(tmp)
    rows = list(csv.DictReader(io.StringIO(hd.decode("ascii"))))
    assert len(rows) == ROWS
    m70 = [float(r["mB_corr"]) - float(r["MU"]) for r in csv.DictReader(io.StringIO(meta.decode("ascii")))]
    assert len(m70) == ROWS and max(m70) - min(m70) < 0.0002, "mB_corr - MU is not one number"
    counts = {}
    for r in rows:
        name = SURVEYS[r["IDSURVEY"]]
        counts[name] = counts.get(name, 0) + 1
    z = [float(r["zHD"]) for r in rows]
    cond = {
        "source": "The DES SN Working Group, DES Supernova 5YR Data Release, version 1.2, Zenodo 12720778",
        "url": URL,
        "doi": "10.5281/zenodo.12720778",
        "licence": "CC-BY-4.0",
        "read_on": READ_ON,
        "source_sha256_as_read": SHA,
        "source_bytes": SIZE,
        "hd_member": hd_name,
        "metadata_member": meta_name,
        "supernovae": len(rows),
        "by_survey": dict(sorted(counts.items(), key=lambda kv: -kv[1])),
        "zHD_min": min(z),
        "zHD_max": max(z),
        "below_z_0.1": sum(1 for v in z if v < 0.1),
        "M70": round(statistics.fmean(m70), 4),
        "columns": {
            "CID": "the name of the supernova in its survey",
            "IDSURVEY": "the survey: " + ", ".join(f"{k} {v}" for k, v in SURVEYS.items()),
            "zCMB, zHEL": "the redshift in the frame of the cosmic microwave background, and as seen from the Sun",
            "zHD": "the redshift of the Hubble diagram, in the frame of the background and corrected for "
                   "the peculiar velocity of the host",
            "MU": "the distance modulus, computed for H0 = 70 km/s/Mpc (MU = mB_corr - M70)",
            "MUERR_FINAL": "the statistical uncertainty of MU, with the intrinsic scatter, enlarged for the "
                           "chance that the supernova is not of type Ia",
        },
        "notes": [
            "MU fixes only the difference M - 5 log10 H0; H0 needs an absolute magnitude calibrated elsewhere.",
            "The covariance with the systematic uncertainties is in the zip and is not kept here.",
        ],
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "hd.csv"), "wb") as fh:
        fh.write(hd)
    with open(os.path.join(OUT, "conditions.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(cond, indent=1) + "\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            with open(os.path.join(OUT, name), "rb") as g:
                fh.write(f"{hashlib.sha256(g.read()).hexdigest()}  extract/{name}\n")
    print(json.dumps({k: cond[k] for k in ("supernovae", "by_survey", "below_z_0.1", "M70")}))


def check():
    want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
    bad = []
    for f in FILES:
        with open(os.path.join(OUT, f), "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != want.get(f"extract/{f}"):
                bad.append(f)
    with open(os.path.join(OUT, "conditions.json"), encoding="utf-8") as fh:
        cond = json.load(fh)
    with open(os.path.join(OUT, "hd.csv"), encoding="ascii") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == cond["supernovae"] == sum(cond["by_survey"].values())
    print("ok" if not bad else f"changed: {', '.join(bad)}")
    return not bad


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if check() else 1)
    write(sys.argv)
