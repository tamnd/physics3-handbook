"""Fetch the masses, radii, temperatures and luminosities of the stars of detached eclipsing binaries, for A1 chapter 8.

Source: G. Torres, J. Andersen and A. Gimenez (2010), "Accurate masses and radii of normal stars: modern results and
applications", Astron. Astrophys. Rev. 18, 67, Tables 1 and 2, read from VizieR (catalogue J/other/A+ARV/18.67,
tables table1 and table2) at the mirror of the CfA (https://vizier.cfa.harvard.edu/viz-bin/asu-tsv), or at the CDS
when the mirror does not answer. Fetched on 2026-12-23.

The catalogue holds the 95 systems of the paper, 94 detached eclipsing binaries and alpha Centauri, so 190 stars. For
every star the mass and the radius are known to 3 percent or better. Table 1 gives, for each star, the spectral type,
the mass and the radius (solar units), the effective temperature (K), log g (cgs), log L/L_sun and the uncertainty of
each. Table 2 gives the name of each system and marks the three systems whose stars have not yet reached the main
sequence. The VizieR column Name of Table 1 holds a name of each star; the program takes the name of the system from
Table 2 instead. The period of Table 1 is not used.

Extract:
  extract/stars.csv: one row per star, in the order of the paper (from the most massive system to the least): seq (the
    number of the system, 1 to 95), system, component (A or B), sp_type, mass and mass_error (M_sun), radius and
    radius_error (R_sun), teff and teff_error (K), logg (log10 of g in cm/s^2), log_l and log_l_error (log10 L/L_sun),
    pms (1 for the stars of the three pre-main-sequence systems, else 0).

Use:
    python3 -I fetch.py DIR

DIR is a new, empty directory for the downloaded files, which are not in the repository. The program writes the
extract and compares its SHA-256 with SHA256SUMS (or writes SHA256SUMS if it is missing).

Checks: 190 stars in 95 systems, two in each; every mass and radius known to 3 percent or better (to the rounding of
the table); masses from 0.2 to 28 M_sun; three pre-main-sequence systems; the slope of log L against log M by least
squares over the stars with log g >= 3.5 that are not pre-main-sequence lies between 3.5 and 4.5.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
CAT = "J/other/A%2BARV/18.67"
T1 = "?-source=" + CAT + "/table1&-out.max=unlimited&-out=Seq,Comp,SpType,Mass,e_Mass,Rad,e_Rad,Teff,e_Teff,logg,logL,e_logL"
T2 = "?-source=" + CAT + "/table2&-out.max=unlimited&-out=Seq,Name,n_Name"
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}


def get(query: str, path: str) -> list[dict]:
    """Download one table as tab-separated values (kept in path), and return its rows as dicts of stripped strings."""
    if not os.path.exists(path):
        for base in VIZIER:
            try:
                with urllib.request.urlopen(urllib.request.Request(base + query, headers=UA), timeout=300) as r:
                    raw = r.read()
                if b"\nSeq\t" in raw or raw.startswith(b"Seq\t"):
                    break
            except OSError:
                continue
        else:
            sys.exit("VizieR did not answer")
        with open(path, "wb") as f:
            f.write(raw)
    with open(path, encoding="utf-8") as f:
        lines = [x.rstrip("\n") for x in f if x.rstrip("\n") and not x.startswith("#")]
    head = lines[0].split("\t")
    rows = []
    for line in lines[3:]:  # the header, the units and the dashes
        p = line.split("\t")
        rows.append({k: v.strip() for k, v in zip(head, p)})
    return rows


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    d = sys.argv[1]
    os.makedirs(EXTRACT, exist_ok=True)
    systems = {int(r["Seq"]): r for r in get(T2, os.path.join(d, "table2.tsv"))}
    stars = get(T1, os.path.join(d, "table1.tsv"))
    assert len(systems) == 95, len(systems)
    assert len(stars) == 190, len(stars)
    rows = []
    for r in stars:
        s = systems[int(r["Seq"])]
        m, em, rad, er = (float(r[k]) for k in ("Mass", "e_Mass", "Rad", "e_Rad"))
        assert em <= 0.03 * m + 0.0005 and er <= 0.03 * rad + 0.0005, (s["Name"], m, em, rad, er)
        rows.append([r["Seq"], s["Name"], r["Comp"], r["SpType"], r["Mass"], r["e_Mass"], r["Rad"], r["e_Rad"],
                     r["Teff"], r["e_Teff"], r["logg"], r["logL"], r["e_logL"], "1" if s["n_Name"] == "*" else "0"])
    rows.sort(key=lambda x: (int(x[0]), x[2]))
    seqs = [int(x[0]) for x in rows]
    assert all(seqs.count(k) == 2 for k in range(1, 96))
    ms = [float(x[4]) for x in rows]
    assert 0.2 < min(ms) < 0.25 and 27 < max(ms) < 28, (min(ms), max(ms))
    assert sum(x[13] == "1" for x in rows) == 6
    pts = [(math.log10(float(x[4])), float(x[11])) for x in rows if float(x[10]) >= 3.5 and x[13] == "0"]
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    assert 3.5 < slope < 4.5, slope
    print(f"{n} main-sequence stars, slope {slope:.3f}")

    out = os.path.join(EXTRACT, "stars.csv")
    with open(out, "w", newline="") as f:
        f.write("# Detached eclipsing binaries of Torres, Andersen and Gimenez (2010), Tables 1 and 2, from VizieR "
                "J/other/A+ARV/18.67, by data/A1/eclipsing-binaries/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["seq", "system", "component", "sp_type", "mass", "mass_error", "radius", "radius_error", "teff",
                    "teff_error", "logg", "log_l", "log_l_error", "pms"])
        w.writerows(rows)

    sums = os.path.join(HERE, "SHA256SUMS")
    with open(out, "rb") as f:
        line = f"{hashlib.sha256(f.read()).hexdigest()}  extract/{os.path.basename(out)}"
    if os.path.exists(sums):
        with open(sums) as f:
            print("as before:" if line in f.read().split("\n") else "changed:", line)
    else:
        with open(sums, "w") as f:
            f.write(line + "\n")
        print("wrote SHA256SUMS")


if __name__ == "__main__":
    main()
