"""Write the extract of the eight measurements that fixed the Planck constant for the SI of 2019, and check it.

Source: D. B. Newell, F. Cabiati, J. Fischer, K. Fujii, S. G. Karshenboim, H. S. Margolis, E. de Mirandés, P. J. Mohr,
F. Nez, K. Pachucki, T. J. Quinn, B. N. Taylor, M. Wang, B. M. Wood and Z. Zhang, "The CODATA 2017 values of h, e, k,
and N_A for the revision of the SI", Metrologia 55, L13-L16 (2018), doi:10.1088/1681-7575/aa950a, open access under
the Creative Commons Attribution 3.0 licence. Table 1 of the paper lists the key input data of the CODATA 2017 special
adjustment. Eight of them fix the Planck constant: four values of h from Kibble balances and four values of the
Avogadro constant N_A from the X-ray crystal density (XRCD) method, which counts the atoms of a sphere of silicon 28.

The paper gives its data as a printed table, not as a data file, so there is nothing to download as data. The eight
values below were typed from Table 1, with the value, the standard uncertainty in the last digits (the concise form
of the table) and the relative standard uncertainty that the table prints. The PDF that they were typed from had the
SHA-256 sum PDF_SHA256 (https://iopscience.iop.org/article/10.1088/1681-7575/aa950a/pdf, read on 2026-12-21).

A value of N_A gives a value of h through the molar Planck constant N_A h, which other measurements (of the Rydberg
constant, the fine-structure constant and the relative atomic mass of the electron) fixed to 5 parts in 10^10 before
2019: h = (N_A h) / N_A. The extract uses for N_A h the product of the exact values of h and N_A of the SI of 2019,
which differs from the CODATA 2014 value of N_A h by 4.7 parts in 10^10, less than one twentieth of the smallest
relative uncertainty of the eight values. The uncertainty of N_A h is left out for the same reason.

Run: python fetch.py           writes extract/planck.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys
from decimal import Decimal, getcontext

getcontext().prec = 28
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("planck.csv", "conditions.json")
PDF_SHA256 = "c31d70b571225d258fd5e2f75c15679c3ccc30e51e8ca5519429089c854de55a"

H_SI = Decimal("6.62607015e-34")         # J s, exact since 20 May 2019
NA_SI = Decimal("6.02214076e23")         # 1/mol, exact since 20 May 2019
NA_H = H_SI * NA_SI                      # the molar Planck constant, J s/mol
H_CODATA2017 = (Decimal("6.626070150e-34"), Decimal("0.000000069e-34"))   # Table 2 of the paper

# (identification, first author and year, method, quantity, value, standard uncertainty, the printed u_r)
# The values are in J s for h and in 1/mol for N_A, as Table 1 prints them.
TABLE = [
    ("NIST-15", "Schlamminger et al 2015", "Kibble balance", "h", "6.62606936e-34", "0.00000038e-34", "5.7e-8"),
    ("NRC-17", "Wood et al 2017", "Kibble balance", "h", "6.626070133e-34", "0.000000060e-34", "9.1e-9"),
    ("NIST-17", "Haddad et al 2017", "Kibble balance", "h", "6.626069934e-34", "0.000000088e-34", "1.3e-8"),
    ("LNE-17", "Thomas et al 2017", "Kibble balance", "h", "6.62607040e-34", "0.00000038e-34", "5.7e-8"),
    ("IAC-11", "Azuma et al 2015", "XRCD", "N_A", "6.02214095e23", "0.00000018e23", "3.0e-8"),
    ("IAC-15", "Azuma et al 2015", "XRCD", "N_A", "6.02214070e23", "0.00000012e23", "2.0e-8"),
    ("IAC-17", "Bartl et al 2017", "XRCD", "N_A", "6.022140526e23", "0.000000070e23", "1.2e-8"),
    ("NMIJ-17", "Kuramoto et al 2017", "XRCD", "N_A", "6.02214078e23", "0.00000015e23", "2.4e-8"),
]


def rows():
    out = []
    for ident, who, method, q, v, u, ur in TABLE:
        v, u = Decimal(v), Decimal(u)
        h, uh = (v, u) if q == "h" else (NA_H / v, NA_H / v * u / v)
        out.append((ident, who, method, q, v, u, Decimal(ur), h, uh))
    return out


def table() -> str:
    lines = ["id,source,method,quantity,value,uncertainty,ur_printed,h_J_s,u_h_J_s"]
    for ident, who, method, q, v, u, ur, h, uh in rows():
        lines.append(f"{ident},{who},{method},{q},{v:.10e},{u:.2e},{ur:.1e},{h:.10e},{uh:.2e}")
    return "\n".join(lines) + "\n"


CONDITIONS = {
    "source": "Newell et al 2018, Metrologia 55, L13-L16, doi:10.1088/1681-7575/aa950a, Table 1 (CC BY 3.0)",
    "quantity": "the Planck constant h, from Kibble balances and from the Avogadro constant by the XRCD method",
    "columns": {
        "id": "the identification of the result in Table 1",
        "source": "the paper of the result, as Table 1 cites it",
        "method": "Kibble balance, or XRCD (the X-ray crystal density method with a sphere of silicon 28)",
        "quantity": "the quantity that the experiment measured, h or N_A",
        "value": "the measured value, in J s for h and in 1/mol for N_A",
        "uncertainty": "its standard uncertainty, from the concise form of Table 1",
        "ur_printed": "the relative standard uncertainty that Table 1 prints",
        "h_J_s": "the value of h, in J s; for an XRCD result, (N_A h) / N_A",
        "u_h_J_s": "the standard uncertainty of that value of h, in J s",
    },
    "molar_planck_constant": "N_A h = 3.990312712893431e-10 J s/mol, the product of the exact values of 2019",
    "codata_2017_h": "6.626070150(69)e-34 J s, the adjusted value of Table 2; the SI fixed h = 6.62607015e-34 J s",
    "expansion_factor": "CODATA multiplied the uncertainties of the eight data by 1.7 in its adjustment",
    "rows": len(TABLE),
}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(TABLE) == 8
    for ident, who, method, q, v, u, ur, h, uh in rows():
        assert abs(u / v / ur - 1) < Decimal("0.06"), (ident, u / v, ur)   # the printed u_r, to its two digits
        assert abs(h / H_SI - 1) < Decimal("1.5e-7"), ident
    w = [1 / uh ** 2 for *_, uh in rows()]
    mean = sum(wi * r[7] for wi, r in zip(w, rows())) / sum(w)
    assert abs(mean - H_CODATA2017[0]) < H_CODATA2017[1], mean          # the weighted mean is near the adjusted h
    assert H_SI == Decimal("6.62607015e-34") and abs(H_CODATA2017[0] - H_SI) < Decimal("1e-42")


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "planck.csv"), "w", newline="\n") as f:
        f.write(table())
    with open(os.path.join(OUT, "conditions.json"), "w", newline="\n") as f:
        json.dump(CONDITIONS, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")


def check():
    checks()
    sums = dict(reversed(line.split("  ")) for line in open(os.path.join(HERE, "SHA256SUMS")).read().splitlines())
    for name in FILES:
        assert sums[f"extract/{name}"] == sha(os.path.join(OUT, name)), name
    assert open(os.path.join(OUT, "planck.csv")).read() == table()
    print("planck-2017: the extract matches SHA256SUMS and the table")


if __name__ == "__main__":
    check() if "--check" in sys.argv else write()
