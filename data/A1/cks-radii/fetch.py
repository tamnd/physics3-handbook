"""Fetch the radii of the 900 planets of Kepler in the sample of the California-Kepler Survey that Fulton and his
colleagues used to find the radius valley (fulton2017), for the figure fig:exo-valley of A1 Chapter 13
(figs/A1/a1-13-valley.py).

Source: B. J. Fulton, E. A. Petigura, A. W. Howard and others (2017), "The California-Kepler Survey. III. A Gap in the
Radius Distribution of Small Planets", Astron. J. 154, 109, Table 2 (the planets of the filtered sample with their
detection statistics), read from VizieR (catalogue J/AJ/154/109, table table2) at the mirror of the CfA
(https://vizier.cfa.harvard.edu/viz-bin/asu-tsv), or at the CDS when the mirror does not answer. Fetched on
2026-12-24.

The program asks for the columns KOI (the number of the Kepler object of interest), Per (the period, days), Rad,
E_Rad and e_Rad (the radius of the planet and its upper and lower errors, Earth radii), DProb (the chance that the
search detects the planet), TProb (the chance of a transit) and Weight (the weight of the planet in the counts of
occurrence, one over its search completeness).

Extract:
  extract/cks-radii.csv: one row per planet, in the order of the table: koi, period_d, radius_re, radius_hi_re,
    radius_lo_re, p_det, p_transit, weight.

Use:
    python3 -I fetch.py DIR

DIR is a new, empty directory for the downloaded file, which is not in the repository. The program writes the extract
and compares its SHA-256 with SHA256SUMS (or writes SHA256SUMS if it is missing).

Checks: 900 planets with periods under 100 days and radii from 0.28 to 21.41 Earth radii. In bins of 0.06 in the
logarithm of the radius, starting at 0.5 Earth radii, the bin from 1.73 to 1.99 holds fewer planets than the bins on
either side of it, by more than a third: this is the valley.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.parse
import urllib.request

VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
QUERY = {"-source": "J/AJ/154/109/table2", "-out": "KOI,Per,Rad,E_Rad,e_Rad,DProb,TProb,Weight",
         "-out.max": "unlimited"}
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")


def get(dirname: str) -> str:
    path = os.path.join(dirname, "table2.tsv")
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


def main():
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    os.makedirs(sys.argv[1], exist_ok=True)
    out = []
    for r in rows(get(sys.argv[1])):
        out.append((r["KOI"], float(r["Per"]), float(r["Rad"]), float(r["E_Rad"]), float(r["e_Rad"]),
                    float(r["DProb"]), float(r["TProb"]), float(r["Weight"])))
    assert len(out) == 900, len(out)
    rad = [x[2] for x in out]
    assert min(rad) == 0.28 and max(rad) == 21.41 and max(x[1] for x in out) < 100, (min(rad), max(rad))
    count = [0] * 30
    for r in rad:
        i = math.floor((math.log10(r) - math.log10(0.5)) / 0.06)
        if 0 <= i < 30:
            count[i] += 1
    low, mid, high = count[8], count[9], count[10]  # 1.51 to 1.73, 1.73 to 1.99, 1.99 to 2.29
    assert mid < 2 / 3 * min(low, high), count
    os.makedirs(EXTRACT, exist_ok=True)
    path = os.path.join(EXTRACT, "cks-radii.csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["koi", "period_d", "radius_re", "radius_hi_re", "radius_lo_re", "p_det", "p_transit", "weight"])
        for x in out:
            w.writerow([x[0], f"{x[1]:.8f}", f"{x[2]:.2f}", f"{x[3]:.2f}", f"{x[4]:.2f}", f"{x[5]:.3f}", f"{x[6]:.4f}",
                        f"{x[7]:.2f}"])
    print(f"{len(out)} planets, radii {min(rad)} to {max(rad)} Earth radii; "
          f"{low}, {mid} and {high} planets from 1.51 to 1.73, 1.73 to 1.99 and 1.99 to 2.29 Earth radii")
    new = f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/cks-radii.csv\n"
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
