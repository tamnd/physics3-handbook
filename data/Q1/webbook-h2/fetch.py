"""Fetch the heat capacity of normal hydrogen gas at low temperature from the NIST Chemistry WebBook.

Source: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in
NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/fluid/.
The WebBook computes the properties of normal hydrogen from the equation of state of Leachman, Jacobsen, Penoncello
and Lemmon, J. Phys. Chem. Ref. Data 38, 721 (2009). Fetched on 2026-12-22: an isobar at 0.001 MPa (1 kPa) from 15 K
to 400 K in steps of 5 K.

Normal hydrogen is the hydrogen of a gas bottle: three molecules in four are ortho-hydrogen and one is para-hydrogen,
and at low temperature the two forms do not turn into each other in the time of a measurement. At 1 kPa the gas is
near ideal at every temperature of the isobar, and it stays a gas down to 15 K.

The extract has the temperature (K) and the molar heat capacities C_V and C_p (J/(mol K)) as the WebBook gives
them, to five significant digits.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/webbook-h2.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

QUERY = {"Action": "Data", "Wide": "on", "ID": "C1333740", "Type": "IsoBar", "Digits": "5", "P": "0.001",
         "THigh": "400", "TLow": "15", "TInc": "5", "RefState": "DEF", "TUnit": "K", "PUnit": "MPa",
         "DUnit": "mol/l", "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
URL = "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(QUERY)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "webbook-h2")
OUT = os.path.join(HERE, "extract", "h2-isobar.csv")


def fetch() -> list[dict]:
    path = os.path.join(RAW, "h2-isobar-0.001MPa.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = open(path, encoding="utf-8").read().splitlines()
    head = lines[0].split("\t")
    assert head[0] == "Temperature (K)" and "Cv (J/mol*K)" in head and "Cp (J/mol*K)" in head, head
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = fetch()
    assert all(r["Phase"] == "vapor" for r in rows)
    out = [(r["Temperature (K)"], r["Cv (J/mol*K)"], r["Cp (J/mol*K)"]) for r in rows]
    assert len(out) == 78 and out[0] == ("15.000", "12.484", "20.840"), (len(out), out[0])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Normal hydrogen at 0.001 MPa from the NIST Chemistry WebBook (SRD 69; Leachman and others 2009), by"
                " data/Q1/webbook-h2/fetch.py; T in K, C_V and C_p in J/(mol K)\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["T_K", "Cv_J_molK", "Cp_J_molK"])
        w.writerows(out)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the WebBook")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/h2-isobar.csv\n")
    print(f"{len(out)} temperatures, from {out[0][0]} K to {out[-1][0]} K")


if __name__ == "__main__":
    main()
