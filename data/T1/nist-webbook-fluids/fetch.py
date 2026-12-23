"""Fetch the heat capacities of helium, nitrogen, carbon dioxide and liquid water from the NIST Chemistry WebBook.

Source: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in
NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/fluid/.
The WebBook computes each property from the reference equation of state of the fluid. Fetched on 2026-12-22:

  gases.csv  isobars of helium (C7440597), nitrogen (C7727379) and carbon dioxide (C124389) at 0.101325 MPa
             (one standard atmosphere), from 250 K to 1000 K in steps of 50 K; C_V and C_p in J/(mol K).
  water.csv  an isobar of liquid water (C7732185) at 0.101325 MPa, from 273.16 K (the WebBook starts at the triple point) to 368.16 K in steps of 5 K;
             C_V and C_p in J/(kg K).

The extract keeps the temperature and the two heat capacities as the WebBook gives them, to five significant
digits (the water values are the WebBook's J/(g K) times 1000).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-webbook-fluids.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-webbook-fluids")
GASES = [("He", "helium", "C7440597"), ("N2", "nitrogen", "C7727379"), ("CO2", "carbon dioxide", "C124389")]


def query(cas: str, low: str, high: str, inc: str, hunit: str, dunit: str) -> str:
    q = {"Action": "Data", "Wide": "on", "ID": cas, "Type": "IsoBar", "Digits": "5", "P": "0.101325",
         "THigh": high, "TLow": low, "TInc": inc, "RefState": "DEF", "TUnit": "K", "PUnit": "MPa",
         "DUnit": dunit, "HUnit": hunit, "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
    return "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)


def fetch(name: str, url: str) -> list[dict]:
    path = os.path.join(RAW, name + ".txt")
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = open(path, encoding="utf-8").read().splitlines()
    head = lines[0].split("\t")
    assert head[0] == "Temperature (K)", head
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def write(name: str, comment: str, header: list[str], rows: list) -> str:
    out = os.path.join(HERE, "extract", name)
    with open(out, "w", newline="") as f:
        f.write("# " + comment + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return hashlib.sha256(open(out, "rb").read()).hexdigest()


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    gas_rows = []
    for formula, _, cas in GASES:
        rows = fetch(formula, query(cas, "250", "1000", "50", "kJ/mol", "mol/l"))
        assert len(rows) == 16 and all(r["Phase"] == "vapor" for r in rows), (formula, len(rows))
        gas_rows += [(formula, r["Temperature (K)"], r["Cv (J/mol*K)"], r["Cp (J/mol*K)"]) for r in rows]
    water = fetch("H2O", query("C7732185", "273.15", "368.15", "5", "kJ/kg", "kg/m3"))
    assert len(water) == 20 and all(r["Phase"] == "liquid" for r in water), len(water)
    water_rows = [(r["Temperature (K)"], f"{float(r['Cv (J/g*K)']) * 1000:.1f}", f"{float(r['Cp (J/g*K)']) * 1000:.1f}")
                  for r in water]
    # checks against the values that the book prints
    he300 = [r for r in gas_rows if r[0] == "He" and r[1] == "300.00"][0]
    n2300 = [r for r in gas_rows if r[0] == "N2" and r[1] == "300.00"][0]
    assert he300[2:] == ("12.473", "20.786") and n2300[2:] == ("20.819", "29.172"), (he300, n2300)
    sums = {
        "extract/gases.csv": write(
            "gases.csv", "He, N2 and CO2 at 0.101325 MPa from the NIST Chemistry WebBook (SRD 69), by"
            " data/T1/nist-webbook-fluids/fetch.py; T in K, C_V and C_p in J/(mol K)",
            ["formula", "T_K", "Cv_J_molK", "Cp_J_molK"], gas_rows),
        "extract/water.csv": write(
            "water.csv", "liquid water at 0.101325 MPa from the NIST Chemistry WebBook (SRD 69; IAPWS-95), by"
            " data/T1/nist-webbook-fluids/fetch.py; T in K, c_V and c_p in J/(kg K)",
            ["T_K", "cv_J_kgK", "cp_J_kgK"], water_rows),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        old = dict(reversed(ln.split()) for ln in open(path) if ln.strip())
        for name, digest in sums.items():
            print(name, "is as before" if old.get(name) == digest else
                  f"changed: SHA-256 {digest}, before {old.get(name)}; check the WebBook")
    else:
        with open(path, "w") as f:
            f.writelines(f"{d}  {n}\n" for n, d in sums.items())
    print(f"{len(gas_rows)} rows of gases, {len(water_rows)} rows of water")


if __name__ == "__main__":
    main()
