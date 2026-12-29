"""Write the extract of the Hubble diagram of the DES 5-year supernovae, and check it.

Source: The DES SN Working Group, "DES Supernova 5YR Data Release", version 1.2, Zenodo record 12720778,
doi:10.5281/zenodo.12720778, the file DES-SN5YR-1.2.zip (1 534 568 826 bytes) at
https://zenodo.org/records/12720778, under CC BY 4.0, read on 2026-12-28. The Hubble diagram is the file
4_DISTANCES_COVMAT/DES-SN5YR_HD.csv of the zip: 1829 type Ia supernovae, 1635 from DES and 194 from the
low-redshift surveys CfA3, CfA4, CSP and Foundation, with the redshift and the distance modulus of each.

What the script does (the standard library, and numpy for the compressed diagram):
- It downloads the zip into a new temporary folder, checks its size and SHA-256 sum, and deletes it at the end.
- extract/hd.csv is the Hubble diagram as it is in the zip, byte for byte: the columns CID, IDSURVEY, zCMB, zHD,
  zHEL, MU, MUERR_FINAL.
- extract/conditions.json gives the source and the counts by survey, and M70: the standardised peak magnitude
  mB_corr minus MU, read from the file DES-SN5YR_HD+MetaData.csv of the zip and averaged over its 1829 rows.
  It is the same for every supernova to 0.0001: the README of 4_DISTANCES_COVMAT defines MU as mB_corr minus one
  absolute magnitude, and says that the distances assume H0 = 70 km/s/Mpc. The release does not print M70.
- extract/nodes.csv and extract/nodes-cov.csv are the Hubble diagram compressed with its full covariance. The
  covariance of the moduli with the systematic uncertainties (4_DISTANCES_COVMAT/STAT+SYS.txt.gz, 1829 by 1829,
  16 MB compressed) is too large to keep. The script adds MUERR_FINAL squared to its diagonal, as the likelihood
  of the release does, and fits the moduli with a curve that is linear in ln z between 20 nodes, evenly spaced
  in ln z from the smallest zHD to the largest (the method of Betoule and others, 2014). nodes.csv gives the
  redshift and the fitted modulus of each node, and nodes-cov.csv their covariance, 20 rows of 20 numbers. Before
  the fit each modulus is moved by -5 log10((1 + zHEL)/(1 + zHD)), so that a model of the luminosity distance
  (1 + z) D_C(z) at z = zHD applies to it.
- conditions.json also records the fit of flat Lambda-CDM to the full diagram with the full covariance, to the
  full diagram with MUERR_FINAL alone, and to the nodes, each with the offset of the moduli integrated out. The
  nodes must give the same density of matter as the full covariance.

The chapters that use only hd.csv use the uncertainty MUERR_FINAL of each supernova alone.

Run (numpy is needed to write the extract, not to check it):
     python fetch.py               downloads the zip (1.5 GB, into a temporary folder), checks its SHA-256 sum
                                   and writes extract/ and SHA256SUMS
     python fetch.py --from FILE   does the same from a copy of the zip already on the disk
     python fetch.py --check       checks the extract against SHA256SUMS and its counts; needs no network
"""
import csv
import gzip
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
FILES = ("hd.csv", "conditions.json", "nodes.csv", "nodes-cov.csv")
URL = "https://zenodo.org/api/records/12720778/files/DES-SN5YR-1.2.zip/content"
SHA = "fd8e4a5c84c044c4ca6032b308fcb74a314f37246975c3633411146164ec7dba"
SIZE = 1534568826
READ_ON = "2026-12-28"
HD = "4_DISTANCES_COVMAT/DES-SN5YR_HD.csv"
META = "4_DISTANCES_COVMAT/DES-SN5YR_HD+MetaData.csv"
COV = "4_DISTANCES_COVMAT/STAT+SYS.txt.gz"
NODES = 20
C_KMS = 299792.458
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


def mu70(z, om, np):
    """The distance modulus of flat Lambda-CDM with H0 = 70 km/s/Mpc, without radiation, at the redshifts z."""
    zz = np.linspace(0, float(np.max(z)) * 1.0001, 20001)
    f = 1 / np.sqrt(om * (1 + zz) ** 3 + 1 - om)
    dc = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(zz))])
    return 5 * np.log10((1 + z) * C_KMS / 70 * np.interp(z, zz, dc)) + 25


def fit_om(z, mu, ci, np):
    """The posterior of the density of matter on 451 cells from 0.15 to 0.6, flat prior, with a free offset of the
    moduli integrated out: its mean and standard deviation, the best value, the smallest chi-square and the
    offset at the best value."""
    oms = np.linspace(0.15, 0.6, 451)
    one = np.ones(len(mu))
    a = one @ ci @ one
    ll = []
    for om in oms:
        d = mu - mu70(z, om, np)
        b = one @ ci @ d
        ll.append(-(d @ ci @ d - b * b / a) / 2)
    ll = np.array(ll)
    p = np.exp(ll - ll.max())
    p /= p.sum()
    m = float((oms * p).sum())
    k = int(ll.argmax())
    d = mu - mu70(z, oms[k], np)
    return {"om_mean": round(m, 4), "om_sd": round(float(np.sqrt(((oms - m) ** 2 * p).sum())), 4),
            "om_best": round(float(oms[k]), 3), "chi2_min": round(float(-2 * ll[k]), 1),
            "offset_at_best": round(float((one @ ci @ d) / a), 4), "offset_sd": round(float(1 / np.sqrt(a)), 4)}


def compress(rows, cov_gz):
    """The nodes, their covariance and the three fits of flat Lambda-CDM (see the docstring)."""
    import numpy as np
    n = len(rows)
    z = np.array([float(r["zHD"]) for r in rows])
    zh = np.array([float(r["zHEL"]) for r in rows])
    mu = np.array([float(r["MU"]) for r in rows])
    err = np.array([float(r["MUERR_FINAL"]) for r in rows])
    lines = gzip.decompress(cov_gz).decode("ascii").split()
    assert int(lines[0]) == n and len(lines) == n * n + 1
    c = np.array(lines[1:], dtype=float).reshape(n, n)
    assert np.abs(c - c.T).max() < 1e-12, "the covariance is not symmetric"
    c += np.diag(err ** 2)
    mu = mu - 5 * np.log10((1 + zh) / (1 + z))
    ci = np.linalg.inv(c)
    lz = np.log(z)
    nodes = np.linspace(lz.min(), lz.max(), NODES)
    j = np.clip(np.searchsorted(nodes, lz) - 1, 0, NODES - 2)
    t = (lz - nodes[j]) / (nodes[j + 1] - nodes[j])
    a = np.zeros((n, NODES))
    a[np.arange(n), j] = 1 - t
    a[np.arange(n), j + 1] = t
    cb = np.linalg.inv(a.T @ ci @ a)
    mb = cb @ (a.T @ ci @ mu)
    zb = np.exp(nodes)
    zb_text = [f"{v:.5f}" for v in zb]
    mb_text = [f"{v:.6f}" for v in mb]
    cb_text = [[f"{v:.6e}" for v in row] for row in cb]
    # The fit to the nodes uses the numbers as written, so that the check below holds for the files.
    zr = np.array([float(v) for v in zb_text])
    mr = np.array([float(v) for v in mb_text])
    cr = np.array([[float(v) for v in row] for row in cb_text])
    fits = {"full_covariance": fit_om(z, mu, ci, np),
            "uncertainties_alone": fit_om(z, mu, np.diag(1 / err ** 2), np),
            "nodes": fit_om(zr, mr, np.linalg.inv(cr), np)}
    r = mu - a @ mb
    fits["chi2_of_the_curve_through_the_nodes"] = round(float(r @ ci @ r), 1)
    assert abs(fits["nodes"]["om_mean"] - fits["full_covariance"]["om_mean"]) < 0.001
    assert abs(fits["nodes"]["om_sd"] - fits["full_covariance"]["om_sd"]) < 0.0005
    nodes_csv = "z,mu\n" + "".join(f"{a1},{b1}\n" for a1, b1 in zip(zb_text, mb_text))
    cov_csv = "".join(",".join(row) + "\n" for row in cb_text)
    return nodes_csv, cov_csv, fits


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
            cov_name, cov_gz = member(z, COV)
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
    nodes_csv, cov_csv, fits = compress(rows, cov_gz)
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
        "covariance_member": cov_name,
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
        "nodes": {
            "count": NODES,
            "spacing": "even in ln z from the smallest zHD to the largest; the modulus is linear in ln z between nodes",
            "covariance": "STAT+SYS.txt.gz of the zip with MUERR_FINAL squared added to its diagonal",
            "moved_by": "-5 log10((1 + zHEL)/(1 + zHD)) before the fit, so that D_L = (1 + z) D_C(z) at zHD",
            "nodes.csv": "z, the redshift of the node, and mu, its fitted modulus for H0 = 70 km/s/Mpc",
            "nodes-cov.csv": "the covariance of the 20 moduli of the nodes, in the order of nodes.csv",
        },
        "flat_lcdm_fits": fits,
        "flat_lcdm_fits_method": "flat Lambda-CDM without radiation, flat prior on Omega_m on 451 cells from 0.15 "
                                 "to 0.6, the offset of the moduli integrated out with a flat prior; the release "
                                 "gives Omega_m = 0.352 +- 0.017 for the supernovae alone (DES Collaboration 2024)",
        "notes": [
            "MU fixes only the difference M - 5 log10 H0; H0 needs an absolute magnitude calibrated elsewhere.",
            "The full covariance with the systematic uncertainties is in the zip; only its compression onto the "
            "nodes is kept here.",
        ],
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "hd.csv"), "wb") as fh:
        fh.write(hd)
    with open(os.path.join(OUT, "conditions.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(cond, indent=1) + "\n")
    with open(os.path.join(OUT, "nodes.csv"), "w", encoding="ascii", newline="\n") as fh:
        fh.write(nodes_csv)
    with open(os.path.join(OUT, "nodes-cov.csv"), "w", encoding="ascii", newline="\n") as fh:
        fh.write(cov_csv)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            with open(os.path.join(OUT, name), "rb") as g:
                fh.write(f"{hashlib.sha256(g.read()).hexdigest()}  extract/{name}\n")
    print(json.dumps({k: cond[k] for k in ("supernovae", "by_survey", "below_z_0.1", "M70", "flat_lcdm_fits")}))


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
    with open(os.path.join(OUT, "nodes.csv"), encoding="ascii") as fh:
        nodes = list(csv.DictReader(fh))
    with open(os.path.join(OUT, "nodes-cov.csv"), encoding="ascii") as fh:
        cov = [line.split(",") for line in fh if line.strip()]
    n = cond["nodes"]["count"]
    assert len(nodes) == n and len(cov) == n and all(len(row) == n for row in cov)
    print("ok" if not bad else f"changed: {', '.join(bad)}")
    return not bad


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if check() else 1)
    write(sys.argv)
