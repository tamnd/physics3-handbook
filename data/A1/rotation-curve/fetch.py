"""Fetch two measurements of the rotation of the Milky Way for A1 Chapter 10:
1. The circular velocity curve v_c(R) of Eilers, Hogg, Rix and Ness 2019 (ApJ 871, 120), from the Jeans equation
   applied to about 23,000 red giants with APOGEE, WISE, 2MASS and Gaia data: their Table 1 (R, v_c, and the lower
   and upper errors), 38 rows from R = 5.27 to 24.82 kpc.
2. The HI terminal velocities of the first quadrant of McClure-Griffiths and Dickey 2016 (ApJ 831, 124, "Milky Way
   Kinematics. II. A Uniform Inner Galaxy H I Terminal Velocity Curve"), from the VLA Galactic Plane Survey: Galactic
   longitude, measured terminal velocity, and the terminal velocity of their fitted rotation curve, 748 rows from
   l = 18.4 to 67 deg.

Sources, fetched on 2026-12-23:
- Eilers et al.: the arXiv source of 1810.09466v2, https://arxiv.org/src/1810.09466v2 (a gzipped tar, SHA-256
  checked). Table 1 is the deluxetable with the label tab:measurements in main.tex; the lines that start with % (nine
  rows below R = 5 kpc, left out of the paper) are dropped. ApJ 871, 120 has no VizieR table.
- McClure-Griffiths and Dickey: VizieR J/ApJ/831/124/table1, columns GLON, vLSR (measured) and vMOD (predicted),
  by an ASU query (the CfA mirror first, then CDS), and the arXiv source of 1608.03683v1,
  https://arxiv.org/src/1608.03683v1 (SHA-256 checked), only to check the sentences on R_0, Theta_0 and the fit.
  The terminal velocities of the fourth quadrant (McClure-Griffiths and Dickey 2007, ApJ 671, 427, from the SGPS) are
  not on VizieR and are not here.

The assumptions, checked in the TeX sources by the script:
- Eilers et al.: R_sun = 8.122 +- 0.031 kpc (GRAVITY 2018), z_sun about 0.025 kpc, and the velocity of the Sun
  relative to the Galactic centre (-11.1, 245.8, 7.8) km/s; they need no local standard of rest. They find
  v_c(R_sun) = 229.0 +- 0.2 km/s and a slope of -1.7 +- 0.1 km/s/kpc.
- McClure-Griffiths and Dickey: the IAU values R_0 = 8.5 kpc and Theta_0 = 220 km/s, R_t = R_0 |sin l| and
  Theta(R) = |V_t| + Theta_0 |sin l|; the joint fit of both quadrants is Theta(R)/Theta_0 = 0.171 (R/R_0) + 0.889.
  The HI data have a resolution of 1 arcmin and 0.83 km/s channels.

What the script writes:
- extract/eilers2019-vc.csv: R_kpc, vc_kms, sigma_minus_kms, sigma_plus_kms (as printed).
- extract/hi-terminal-velocities.csv: l_deg, vt_kms (measured), vt_model_kms (from the fit), as on VizieR.
- extract/assumptions.csv: paper, quantity, value, where (the sentence of the source that gives it).

Run: python fetch.py. The cache is $XDG_CACHE_HOME/physics3/rotation-curve.
"""
import csv
import gzip
import hashlib
import io
import os
import re
import socket
import sys
import tarfile
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "rotation-curve")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
EILERS = dict(url="https://arxiv.org/src/1810.09466v2", name="arxiv-1810.09466v2.tar.gz", tex="main.tex",
              sha="91e22a3c7fe25f89ea18d995a90b76fdac925407d1d62a6d752df80e9c00f7ca")
MGD = dict(url="https://arxiv.org/src/1608.03683v1", name="arxiv-1608.03683v1.tar.gz", tex="ms_v2.2.tex",
           sha="e51375cf9f14f6322666dd5bf3424ccac41676629c8f73ed047d26f41ee684a6")
QUERY = "-source=J/ApJ/831/124/table1&-out=GLON,vLSR,vMOD&-out.max=unlimited"
# (paper, quantity, value, a string that must be in the TeX source, with its white space squeezed)
CHECKS = [
    ("Eilers et al. 2019", "R_sun (kpc)", "8.122 +- 0.031",
     r"the distance from the Sun to the Galactic center $R_{\odot} = 8.122 \pm 0.031$~kpc \citep{gravity2018}"),
    ("Eilers et al. 2019", "z_sun (kpc)", "0.025", r"its height above the Galactic plane $z_{\odot}\approx0.025$~kpc"),
    ("Eilers et al. 2019", "Sun velocity (v_x, v_y, v_z) relative to the Galactic centre (km/s)", "-11.1, 245.8, 7.8",
     r"$v_{\odot,x}\approx -11.1\,\rm km\,s^{-1}$, $v_{\odot,y}\approx 245.8\,\rm km\,s^{-1}$, and "
     r"$v_{\odot,z}\approx 7.8\,\rm km\,s^{-1}$"),
    ("Eilers et al. 2019", "v_c(R_sun) (km/s), result", "229.0 +- 0.2",
     r"$v_{\rm c}(R_{\odot}) = (229.0 \pm 0.2) {\rm\,km\,s^{-1}}$"),
    ("Eilers et al. 2019", "dv_c/dR (km/s/kpc), result", "-1.7 +- 0.1",
     r"with a derivative of $(-1.7\pm0.1)\rm\,km\,s^{-1}\,kpc^{-1}$"),
    ("McClure-Griffiths and Dickey 2016", "R_0 (kpc)", "8.5",
     r"where we use IAU standard values of $R_0 = 8.5$ kpc and $\Theta_0 = 220~{\rm km~s^{-1}}$."),
    ("McClure-Griffiths and Dickey 2016", "Theta_0 (km/s)", "220",
     r"where we use IAU standard values of $R_0 = 8.5$ kpc and $\Theta_0 = 220~{\rm km~s^{-1}}$."),
    ("McClure-Griffiths and Dickey 2016", "fit Theta(R)/Theta_0 = a R/R_0 + b, both quadrants", "a = 0.171, b = 0.889",
     r"$\Theta(R)/\Theta_0 = 0.171 (R/R_0) + 0.889$"),
    ("McClure-Griffiths and Dickey 2016", "HI data: resolution, channel width", "1 arcmin, 0.83 km/s",
     r"resolution of $1\arcmin$ with rms noise of 2 K of brightness temperature, $T_b$, in each "
     r"$0.83~{\rm km~s^{-1}}$ velocity channel"),
]

_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def get(urls: list[str], name: str, check=None) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for url in urls:
            try:
                data = download(url)
            except OSError:
                continue
            if check is None or check(data):
                break
        else:
            sys.exit(f"no answer for {name}")
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def tex(spec: dict) -> str:
    data = get([spec["url"]], spec["name"])
    got = hashlib.sha256(data).hexdigest()
    if got != spec["sha"]:
        sys.exit(f"{spec['name']}: SHA-256 {got}, expected {spec['sha']}")
    print(f"{spec['name']}: SHA-256 checked")
    with tarfile.open(fileobj=io.BytesIO(gzip.decompress(data))) as t:
        return t.extractfile(spec["tex"]).read().decode("utf-8", "replace")


def squeeze(s: str) -> str:
    return " ".join(s.split())


def write(name: str, header: list[str], rows: list[list]) -> None:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    te, tm = tex(EILERS), tex(MGD)
    i = te.index(r"\label{tab:measurements}")
    body = te[te.index(r"\startdata", i) + len(r"\startdata"):te.index(r"\enddata", i)]
    vc = []
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith("%"):
            continue
        p = [v.strip() for v in line.rstrip("\\").strip().rstrip("\\").split("&")]
        if len(p) != 4:
            sys.exit(f"Eilers table: cannot read {line!r}")
        for v in p:
            float(v)
        vc.append(p)
    print(f"Eilers et al. Table 1: {len(vc)} rows, R = {vc[0][0]} to {vc[-1][0]} kpc")
    write("eilers2019-vc.csv", ["R_kpc", "vc_kms", "sigma_minus_kms", "sigma_plus_kms"], vc)

    raw = get([b + "?" + QUERY for b in VIZIER], "J_ApJ_831_124_table1.tsv",
              check=lambda d: b"\nGLON\tvLSR\tvMOD" in d).decode("utf-8", "replace")
    tv, seen = [], False
    for line in raw.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        p = [v.strip() for v in line.split("\t")]
        if p == ["GLON", "vLSR", "vMOD"]:
            seen = True
            continue
        if seen and len(p) == 3 and re.fullmatch(r"-?\d+(\.\d+)?", p[0]):
            tv.append(p)
    print(f"McClure-Griffiths and Dickey 2016 table1: {len(tv)} rows, l = {tv[0][0]} to {tv[-1][0]} deg")
    write("hi-terminal-velocities.csv", ["l_deg", "vt_kms", "vt_model_kms"], tv)

    rows = []
    for paper, q, v, s in CHECKS:
        src = te if paper.startswith("Eilers") else tm
        if squeeze(s) not in squeeze(src):
            sys.exit(f"{paper}: not in the TeX source: {s}")
        rows.append([paper, q, v, s])
    print("the sentences on the assumptions are in the TeX sources")
    write("assumptions.csv", ["paper", "quantity", "value", "where"], rows)

    names = ["assumptions.csv", "eilers2019-vc.csv", "hi-terminal-velocities.csv"]
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in sorted(names))
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as fh:
            fh.write(new)


if __name__ == "__main__":
    main()
