"""Write the extract of the heat capacity of diamond by H. F. Weber (1875), as Einstein (1907) tabulated it, and check it.

Source: A. Einstein, "Die Plancksche Theorie der Strahlung und die Theorie der spezifischen Wärme", Annalen der Physik
327 (series 4, volume 22), 180-190 (1907), doi:10.1002/andp.19063270110, the table on page 190. Einstein took the
values of H. F. Weber, "Die specifischen Wärmen der Elemente Kohlenstoff, Bor und Silicium", Annalen der Physik und
Chemie 230 (Poggendorff's Annalen 154), 367-423 and 553-582 (1875), doi:10.1002/andp.18752300307, from the tables of
Landolt and Börnstein. The values below were typed from a scan of volume 22 of the Annalen (archive.org, item
bub_gb_yXgEAAAAYAAJ_2) on 2026-12-22 and read twice.

The table has three columns: the absolute temperature T, the heat capacity c of one gram-atom of diamond in calories
per kelvin (the specific heat times the atomic weight 12), and x = T/(beta nu), which Einstein computed from his
fitted wavelength 11.0 micrometres with beta = 4.86e-11 (his value of h/k). The extract adds C, the same heat capacity
in J/(mol K) with 1 cal = 4.184 J, rounded to 0.001.

Run: python3 -I fetch.py           writes extract/diamond.csv and extract/conditions.json, then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("diamond.csv", "conditions.json")
COLS = "T_K,c_cal_mol_K,x_einstein,C_J_mol_K"
CAL = 4.184

# T (K), c (cal per gram-atom per K), x = T/(beta nu), as printed on page 190
ROWS = [
    (222.4, 0.762, 0.1679), (262.4, 1.146, 0.1980), (283.7, 1.354, 0.2141), (306.4, 1.582, 0.2312),
    (331.3, 1.838, 0.2500), (358.5, 2.118, 0.2705), (413.0, 2.661, 0.3117), (479.2, 3.280, 0.3615),
    (520.0, 3.631, 0.3924), (879.7, 5.290, 0.6638), (1079.7, 5.387, 0.8147), (1258.0, 5.507, 0.9493),
]

CONDITIONS = {
    "source": "Einstein 1907, Ann. Phys. 327, 180-190, table on page 190 (doi:10.1002/andp.19063270110), from the "
              "measurements of H. F. Weber 1875 (doi:10.1002/andp.18752300307)",
    "substance": "diamond",
    "quantity": "heat capacity of one gram-atom (12 g) at the temperature T",
    "einstein_lambda_um": 11.0,
    "einstein_beta_s_K": 4.86e-11,
    "einstein_beta_nu_K": 1325,
    "einstein_3R_cal": 5.94,
    "einstein_fit_point": {"T_K": 331.3, "c_cal_mol_K": 1.838},
    "calorie_J": CAL,
    "columns": {"T_K": "absolute temperature, as printed", "c_cal_mol_K": "heat capacity in cal/(mol K), as printed",
                "x_einstein": "T/(beta nu), as printed", "C_J_mol_K": "c times 4.184, in J/(mol K)"},
    "rows": len(ROWS),
}


def table() -> str:
    lines = [COLS] + [f"{t:g},{c:.3f},{x:.4f},{c * CAL:.3f}" for t, c, x in ROWS]
    return "\n".join(lines) + "\n"


def texts() -> dict[str, str]:
    return {"diamond.csv": table(), "conditions.json": json.dumps(CONDITIONS, indent=2) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    # x = T/(beta nu) with beta nu = 1325 K, to the rounding of the table
    assert all(abs(x * 1325 - t) < 0.6 for t, _, x in ROWS)
    assert all(a[0] < b[0] and a[1] < b[1] for a, b in zip(ROWS, ROWS[1:]))
    assert max(c for _, c, _ in ROWS) < 5.94
    t = texts()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
