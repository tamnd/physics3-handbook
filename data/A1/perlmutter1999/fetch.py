"""Fetch the supernovae of Perlmutter and others 1999, "Measurements of Omega and Lambda from 42 High-Redshift
Supernovae", for A1 Chapter 12 (fig:bbg-sn-hubble).

Source: the LaTeX source of the paper on arXiv, astro-ph/9812133 (the version of 8 December 1998, the one published
as S. Perlmutter, G. Aldering, G. Goldhaber and others, Astrophys. J. 517, 565-586 (1999), perlmutter1999),
https://arxiv.org/e-print/astro-ph/9812133, a gzip-compressed tar file. Fetched on 2026-12-23: 641145 bytes, SHA-256
f4d0ca4e9ac9fb72afdc9440c1a324def861dbc9c40893535c51ffe066c0354b (the script checks it). The script reads one member
of the archive, 40sneemulate.tex, in memory, and takes from it Table 1 (the 42 supernovae of the Supernova Cosmology
Project, SCP, at z = 0.17 to 0.83) and Table 2 (the 18 supernovae of the Calan/Tololo survey, CT, at z = 0.014 to
0.101), as printed between \\startdata and \\enddata.

The columns of the tables (from their notes):
 (1) the IAU name; (2) the redshift z (SCP: geocentric; CT: in the rest frame of the Local Group); (3) its error;
 (4) the peak magnitude of the light-curve fit in the observed band that matches rest-frame B (SCP: R or I; CT: B);
 (5) its error; (6) the Galactic extinction A_X in that band; (7) the K-correction K_BX to rest-frame B;
 (8) m_B^peak = (4) - (6) - (7); (9) the "stretch-luminosity corrected effective B-band peak magnitude",
 m_B^eff = m_X^peak + alpha (s - 1) - K_BX - A_X (Table 2 calls it m_B^corr); (10) the total error of (9), which
 includes an intrinsic scatter of 0.17 mag, 10 % of the extinction, 0.01 mag for the K-correction and 300 km/s of
 peculiar velocity; (11) the fits of Table 3 from which the supernova was left out.
The primary fit of the paper, Fit C, uses 54 of the 60: it leaves out the 6 whose column (11) names C or a range
B--L that holds it (1994H, 1997O, 1996cg and 1996cn of SCP; 1992bo and 1992br of CT). Its result, for a flat
universe, is Omega_M = 0.28 +0.09 -0.08 (chi2 = 56 for 50 degrees of freedom).

The checks (the script stops if one fails):
- 42 SCP rows and 18 CT rows, 11 columns each; the first rows are 1992bi (z 0.458, m_B^eff 23.11 +- 0.46) and 1990O
  (z 0.030, m_B^corr 16.26 +- 0.20), the last 1997ap (z 0.830) and 1993ag (z 0.050);
- column (8) = (4) - (6) - (7) to 0.015 mag for every row (the rounding of the table);
- 54 supernovae in Fit C; z from 0.014 to 0.830.

What the script writes: extract/perlmutter1999-sne.csv, one row a supernova, with the columns sn, sample (SCP or
CT), z, sigma_z, m_peak_obs, sigma_peak_obs, a_ext, k_corr, m_b_peak, m_b_eff, sigma_m_b_eff, excluded_from (the
notes, "" for none) and fit_c (1 if in Fit C); and SHA256SUMS on the first run (later runs compare the extract with
it).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/perlmutter1999.
"""
import csv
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

URL = "https://arxiv.org/e-print/astro-ph/9812133"
SHA = "f4d0ca4e9ac9fb72afdc9440c1a324def861dbc9c40893535c51ffe066c0354b"
MEMBER = "40sneemulate.tex"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "perlmutter1999")
OUT = os.path.join(HERE, "extract", "perlmutter1999-sne.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
FITS = "ABCDEFGHIJKL"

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


def excluded(notes: str) -> set:
    """The fits named in column (11): "E--H" is E to H, "C,D,G--L" is C, D and G to L."""
    out = set()
    for part in filter(None, notes.split(",")):
        a, _, b = part.partition("--")
        out |= set(FITS[FITS.index(a):FITS.index(b or a) + 1])
    return out


def table(tex: str, label: str) -> list:
    """The rows of the deluxetable with the given label, as lists of 11 strings."""
    body = tex[tex.index(r"\label{" + label + "}"):]
    body = body[body.index(r"\startdata") + len(r"\startdata"):body.index(r"\enddata")]
    rows = []
    for line in body.splitlines():
        line = line.split("%")[0].strip()
        if not line:
            continue
        line = re.sub(r"\\\\(\[[^]]*\])?\s*$", "", line).replace("$-$", "-").replace("$+$", "+")
        cells = [c.strip() for c in line.split("&")]
        assert len(cells) == 11, line
        rows.append(cells)
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "astro-ph-9812133.tar.gz")
    if not os.path.exists(path):
        data = download(URL)
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != SHA:
        sys.exit(f"astro-ph/9812133: SHA-256 {got}, expected {SHA}; check the source on arXiv")
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        tex = tar.extractfile(tar.getmember(MEMBER)).read().decode("latin-1")
    assert r"\title{Measurements of $\Omega$ and $\Lambda$ from 42 High-Redshift Supernovae}" in tex
    scp, ct = table(tex, "scpdata"), table(tex, "hamuydata")
    assert len(scp) == 42 and len(ct) == 18, (len(scp), len(ct))
    assert scp[0][:2] == ["1992bi", "0.458"] and scp[0][8:10] == ["23.11", "0.46"], scp[0]
    assert ct[0][:2] == ["1990O", "0.030"] and ct[0][8:10] == ["16.26", "0.20"], ct[0]
    assert scp[-1][:2] == ["1997ap", "0.830"] and ct[-1][:2] == ["1993ag", "0.050"], (scp[-1], ct[-1])
    out = []
    for sample, rows in (("SCP", scp), ("CT", ct)):
        for r in rows:
            v = [float(x) for x in r[1:10]]
            assert abs(v[2] - v[4] - v[5] - v[6]) < 0.015 + 1e-9, r
            notes = r[10].replace(" ", "")
            out.append([r[0], sample] + r[1:10] + [notes, int("C" not in excluded(notes))])
    n_c = sum(r[-1] for r in out)
    assert n_c == 54, n_c
    left = sorted(r[0] for r in out if not r[-1])
    assert left == sorted(["1994H", "1997O", "1996cg", "1996cn", "1992bo", "1992br"]), left
    zs = [float(r[2]) for r in out]
    assert min(zs) == 0.014 and max(zs) == 0.830, (min(zs), max(zs))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Perlmutter and others 1999, Tables 1 (SCP) and 2 (Calan/Tololo), from arXiv astro-ph/9812133,"
                " by data/A1/perlmutter1999/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["sn", "sample", "z", "sigma_z", "m_peak_obs", "sigma_peak_obs", "a_ext", "k_corr", "m_b_peak",
                    "m_b_eff", "sigma_m_b_eff", "excluded_from", "fit_c"])
        w.writerows(out)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the source on arXiv")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/perlmutter1999-sne.csv\n")
    print(f"{len(scp)} SCP and {len(ct)} Calan/Tololo supernovae, z {min(zs)} to {max(zs)}; {n_c} in Fit C "
          f"(left out: {', '.join(left)})")


if __name__ == "__main__":
    main()
