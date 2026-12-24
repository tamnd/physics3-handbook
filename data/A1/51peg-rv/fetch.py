"""Fetch the radial velocities of the star 51 Pegasi (HD 217014) measured at Lick Observatory, for the figure
fig:exo-51peg of A1 Chapter 13 (figs/A1/a1-13-51peg.py).

Source: D. A. Fischer, G. W. Marcy and J. F. P. Spronck (2014), "The Twenty-five Year Lick Planet Search",
Astrophys. J. Suppl. 210, 5, Table 2 (the velocities of 383 stars), read from VizieR (catalogue J/ApJS/210/5, table
table2) at the mirror of the CfA (https://vizier.cfa.harvard.edu/viz-bin/asu-tsv), or at the CDS when the mirror does
not answer. Fetched on 2026-12-24.

The table names each star by its number in the HD catalogue; 51 Pegasi is HD 217014. The program asks for its rows
and keeps the columns JD (the Julian date less 2400000), RVel and e_RVel (the velocity and its error, m/s), SNR (the
signal-to-noise ratio of the spectrum) and CCD (the dewar of the camera). The velocities were measured against the
lines of a cell of iodine, so their zero is arbitrary, and each of the three dewars has its own zero.

Extract:
  extract/51peg-lick.csv: one row per spectrum, in the order of the table: jd (the Julian date), rv_ms, rv_err_ms,
    snr, dewar.

Use:
    python3 -I fetch.py DIR

DIR is a new, empty directory for the downloaded file, which is not in the repository. The program writes the extract
and compares its SHA-256 with SHA256SUMS (or writes SHA256SUMS if it is missing).

Checks: 354 spectra from 1995 to 2011 with the dewars 6, 8 and 13; a sine with a zero for each dewar, fitted by least
squares over the periods 4.2290 to 4.2325 days, has its best period from 4.2306 to 4.2310 days and a semi-amplitude
from 54 to 57 m/s.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.parse
import urllib.request

VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
QUERY = {"-source": "J/ApJS/210/5/table2", "-out": "Name,JD,RVel,e_RVel,SNR,CCD", "-out.max": "2000", "Name": "217014"}
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")


def get(dirname: str) -> str:
    path = os.path.join(dirname, "table2-217014.tsv")
    if not os.path.exists(path):
        err = None
        for base in VIZIER:
            url = base + "?" + urllib.parse.urlencode(QUERY)
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                    data = r.read()
                break
            except OSError as e:
                err = e
        else:
            raise err
        with open(path, "wb") as f:
            f.write(data)
    return open(path, encoding="utf-8").read()


def rows(text: str):
    """The data rows of a VizieR TSV: after the header, the line of units and the line of dashes."""
    lines = [ln for ln in text.splitlines() if ln and not ln.startswith("#")]
    head = [h.strip() for h in lines[0].split("\t")]
    assert lines[2].startswith("--"), lines[2]
    for ln in lines[3:]:
        yield dict(zip(head, (v.strip() for v in ln.split("\t"))))


def solve(a, b):
    """Solve the linear system a x = b by Gaussian elimination with partial pivoting."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def sine_fit(t, v, e, d, period):
    """A zero for each dewar plus A sin + B cos of 2 pi t/P, by weighted least squares; returns chi^2 and K."""
    ds = sorted(set(d))
    xs = [[1.0 if di == k else 0.0 for k in ds] + [math.sin(2 * math.pi * ti / period), math.cos(2 * math.pi * ti / period)]
          for ti, di in zip(t, d)]
    w = [1 / ei ** 2 for ei in e]
    n = len(xs[0])
    a = [[sum(wi * x[i] * x[j] for x, wi in zip(xs, w)) for j in range(n)] for i in range(n)]
    b = [sum(wi * x[i] * vi for x, vi, wi in zip(xs, v, w)) for i in range(n)]
    s = solve(a, b)
    chi = sum(wi * (vi - sum(p * q for p, q in zip(x, s))) ** 2 for x, vi, wi in zip(xs, v, w))
    return chi, math.hypot(s[-2], s[-1])


def main():
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    os.makedirs(sys.argv[1], exist_ok=True)
    out = []
    for r in rows(get(sys.argv[1])):
        assert r["Name"] == "217014", r["Name"]
        out.append((float(r["JD"]) + 2400000, float(r["RVel"]), float(r["e_RVel"]), int(r["SNR"]), int(r["CCD"])))
    assert len(out) == 354, len(out)
    assert sorted({x[4] for x in out}) == [6, 8, 13]
    t = [x[0] for x in out]
    year = lambda jd: 2000 + (jd - 2451544.5) / 365.25
    assert 1995 < year(min(t)) < 1996 and 2011 < year(max(t)) < 2012, (year(min(t)), year(max(t)))
    v, e, d = [x[1] for x in out], [x[2] for x in out], [x[4] for x in out]
    best = min((sine_fit(t, v, e, d, 4.2290 + i * 1e-5)[0], 4.2290 + i * 1e-5) for i in range(351))
    chi, k = sine_fit(t, v, e, d, best[1])
    assert 4.2306 <= best[1] <= 4.2310 and 54 <= k <= 57, (best, k)
    os.makedirs(EXTRACT, exist_ok=True)
    path = os.path.join(EXTRACT, "51peg-lick.csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["jd", "rv_ms", "rv_err_ms", "snr", "dewar"])
        for x in out:
            w.writerow([f"{x[0]:.5f}", f"{x[1]:.2f}", f"{x[2]:.2f}", x[3], x[4]])
    print(f"{len(out)} spectra, {year(min(t)):.2f} to {year(max(t)):.2f}; best period {best[1]:.5f} d, K = {k:.1f} m/s, "
          f"chi2 {chi:.0f} for {len(out) - 5} degrees of freedom")
    new = f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/51peg-lick.csv\n"
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
