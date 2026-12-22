"""Fetch the NIST table of the X-ray mass attenuation coefficients of dry air and write the extract.

Source: J. H. Hubbell and S. M. Seltzer, X-Ray Mass Attenuation Coefficients, version 1.4, NIST Standard Reference
Database 126, Table 4, "Air, Dry (Near Sea Level)", https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/air.html.
Fetched on 2026-12-22.

The page gives, for photon energies from 1 keV to 20 MeV, the mass attenuation coefficient mu/rho (all the ways a
photon leaves the beam, coherent scattering included) and the mass energy-absorption coefficient mu_en/rho, both in
cm^2/g. The extract keeps every row, with the energy written in keV. At the K edge of argon (3.2029 keV) the table has
two rows of the same energy, below and above the edge; the extract keeps both, in the order of the table.

Columns: E_keV is the photon energy in keV, mu_rho_cm2_g the mass attenuation coefficient and muen_rho_cm2_g the mass
energy-absorption coefficient, both in cm^2/g (1 cm^2/g = 0.1 m^2/kg).

Use:
    python3 -I fetch.py DIR

The program downloads the page into DIR (a new, empty directory), writes extract/air.csv, and compares the SHA-256 of
the extract with SHA256SUMS (or writes SHA256SUMS if it is missing). The page itself is not in the repository.

Checks: 38 rows; the energy grows down the table; mu/rho falls down the table except at the edge of argon; mu_en/rho
is never larger than mu/rho.
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

URL = "https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/air.html"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "air.csv")
NUM = re.compile(r"<TD>\s*(\d\.\d+E[+-]\d\d)\s*</TD>", re.I)


def rows_of(html: str) -> list[tuple[float, float, float]]:
    out = []
    for tr in re.split(r"<TR", html, flags=re.I)[1:]:
        nums = NUM.findall(tr)
        if len(nums) == 3:
            out.append((float(nums[0]) * 1000, float(nums[1]), float(nums[2])))
    return out


def check(rows: list[tuple[float, float, float]]) -> None:
    assert len(rows) == 38, len(rows)
    for (e0, m0, _), (e1, m1, _) in zip(rows, rows[1:]):
        assert e1 >= e0, (e0, e1)
        assert m1 < m0 or e1 == e0, (e0, e1)
    for e, m, men in rows:
        assert men <= m, e


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    path = os.path.join(sys.argv[1], "air.html")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    rows = rows_of(open(path, encoding="latin-1").read())
    check(rows)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# NIST X-Ray Mass Attenuation Coefficients (Hubbell and Seltzer, SRD 126, v1.4), Table 4, Air, Dry"
                " (Near Sea Level), by data/A1/nist-xray-air/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["E_keV", "mu_rho_cm2_g", "muen_rho_cm2_g"])
        for e, m, men in rows:
            w.writerow([f"{e:.6g}", f"{m:.4g}", f"{men:.4g}"])
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the table")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/air.csv\n")
    print(f"{len(rows)} rows, from {rows[0][0]:g} keV to {rows[-1][0]:g} keV")


if __name__ == "__main__":
    main()
