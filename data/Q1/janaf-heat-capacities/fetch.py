"""Fetch tables of the NIST-JANAF Thermochemical Tables and write the heat capacities that Q1, Chapters 1 and 3 use.

Source: M. W. Chase Jr., NIST-JANAF Thermochemical Tables, 4th edition, J. Phys. Chem. Ref. Data Monograph 9 (1998),
as served by NIST at https://janaf.nist.gov/tables/<id>.txt. Fetched on 2026-12-22.

Three files:

  h2.csv      The molar heat capacity at constant pressure C_p of hydrogen gas, H2, as an ideal gas at 1 bar, from
              300 K to 6000 K (table H-050). The extract starts at 300 K: below it the table is for hydrogen in
              equilibrium between its ortho and para forms, which is not the normal hydrogen of a gas bottle (see
              data/Q1/webbook-h2). For an ideal gas C_V = C_p - R.
  298K.csv    C_p at 298.15 K of six gases (He, Ar, N2, O2, Cl2, CO2) and twelve solid elements in their standard state.
              For a solid C_p and C_V differ by a few percent at room temperature.
  solids.csv  C_p of solid copper and lead from 100 K to 600 K (tables Cu-001 and Pb-001), for the heat capacity
              of solids at low temperatures in Chapter 3. Lead melts at 600.6 K.

Each row of the tables gives C_p in J/(mol K) to 0.001.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/janaf-heat-capacities.
"""
import csv
import hashlib
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "janaf-heat-capacities")
# (JANAF id, formula, name, phase)
TABLES = [
    ("He-001", "He", "helium", "gas"), ("Ar-001", "Ar", "argon", "gas"), ("N-023", "N2", "nitrogen", "gas"),
    ("O-029", "O2", "oxygen", "gas"), ("Cl-073", "Cl2", "chlorine", "gas"),
    ("C-095", "CO2", "carbon dioxide", "gas"),
    ("Na-001", "Na", "sodium", "solid"), ("Pb-001", "Pb", "lead", "solid"), ("Ni-001", "Ni", "nickel", "solid"),
    ("Fe-003", "Fe", "iron", "solid"), ("Mg-001", "Mg", "magnesium", "solid"), ("Cu-001", "Cu", "copper", "solid"),
    ("W-001", "W", "tungsten", "solid"), ("Al-001", "Al", "aluminium", "solid"),
    ("Si-001", "Si", "silicon", "solid"), ("Be-001", "Be", "beryllium", "solid"),
    ("B-001", "B", "boron", "solid"), ("C-002", "C", "carbon (graphite)", "solid"),
]
H2 = "H-050"


def table(tid: str) -> dict[float, float]:
    """The column C_p of a JANAF table, by temperature."""
    path = os.path.join(RAW, f"{tid}.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(f"https://janaf.nist.gov/tables/{tid}.txt",
                                     headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = open(path, encoding="utf-8").read().splitlines()
    assert lines[1].split("\t")[:2] == ["T(K)", "Cp"], (tid, lines[1])
    out = {}
    for ln in lines[2:]:
        f = ln.split("\t")
        try:
            out[float(f[0])] = f[1]
        except (ValueError, IndexError):
            pass
    return out


def write(name: str, header: str, cols: list[str], rows: list[tuple]):
    path = os.path.join(HERE, "extract", name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        f.write(header + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)
    check(path, f"extract/{name}")


def main():
    os.makedirs(RAW, exist_ok=True)
    h2 = table(H2)
    rows = [(f"{t:g}", cp) for t, cp in sorted(h2.items()) if 300 <= t <= 6000]
    assert rows[0] == ("300", "28.849") and rows[-1][0] == "6000", (rows[0], rows[-1])
    write("h2.csv", "# C_p of H2 (ideal gas, 1 bar) from NIST-JANAF table H-050 (Chase 1998), by "
          "data/Q1/janaf-heat-capacities/fetch.py; T in K, C_p in J/(mol K)", ["T_K", "Cp_J_molK"], rows)
    rows = []
    for tid, formula, name, phase in TABLES:
        rows.append((formula, name, phase, tid, table(tid)[298.15]))
    assert dict((r[0], r[4]) for r in rows)["Cu"] == "24.442"
    write("298K.csv", "# C_p at 298.15 K from the NIST-JANAF tables (Chase 1998), by "
          "data/Q1/janaf-heat-capacities/fetch.py; C_p in J/(mol K)", ["formula", "name", "phase", "janaf_table",
                                                                       "Cp_J_molK"], rows)
    n298 = len(rows)
    rows = []
    for tid, formula in (("Cu-001", "Cu"), ("Pb-001", "Pb")):
        rows += [(formula, f"{t:g}", cp) for t, cp in sorted(table(tid).items()) if 0 < t <= 600]
    assert ("Cu", "100", "16.010") in rows and ("Pb", "100", "24.426") in rows and len(rows) == 14, rows
    write("solids.csv", "# C_p of solid copper and lead from the NIST-JANAF tables Cu-001 and Pb-001 (Chase 1998), "
          "by data/Q1/janaf-heat-capacities/fetch.py; T in K, C_p in J/(mol K)", ["formula", "T_K", "Cp_J_molK"], rows)
    print(f"H2: {len(h2)} temperatures; 298.15 K: {n298} substances; solids: {len(rows)} rows")


def check(path, name):
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        old = {n: h for h, n in (ln.split() for ln in open(sums) if ln.strip())}
    if name in old:
        print(f"{name} is as before" if old[name] == digest else
              f"{name} changed: SHA-256 {digest}, before {old[name]}; check the tables")
    else:
        with open(sums, "a") as f:
            f.write(f"{digest}  {name}\n")


if __name__ == "__main__":
    main()
