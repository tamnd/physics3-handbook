"""Fetch the root mean square charge radii of the ground states of 908 nuclides (Angeli and Marinova 2013).

Source: the ground states of LiveChart of Nuclides of the Nuclear Data Section of the IAEA, through its data
service, https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all (a CSV file). Its columns radius
and unc_r are the table of I. Angeli and K. P. Marinova, "Table of experimental nuclear ground state charge radii:
An update", Atomic Data and Nuclear Data Tables 99, 69-95 (2013), doi:10.1016/j.adt.2011.12.006, in femtometres.
Fetched on 2026-12-23 (the file gives the extraction date 2023-10-18).

The extract has one row for each nuclide with a radius: Z, N, A = Z + N, the symbol, the radius R and its
uncertainty in fm. The service also gives the neutron a value, -0.1149, which is a mean square radius in fm^2
and not a radius; the extract leaves it out. The proton radius of the table, 0.8783 fm, is the value of 2013;
CODATA 2018 gives 0.8414 fm.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/charge-radii.
"""
import csv
import hashlib
import io
import os
import urllib.request

URL = "https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "charge-radii")
OUT = os.path.join(HERE, "extract", "charge-radii.csv")


def fetch() -> list[dict]:
    path = os.path.join(RAW, "ground_states.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = open(path, encoding="utf-8").read()
    assert text.startswith("z,n,symbol,radius,unc_r,"), text[:80]
    return list(csv.DictReader(io.StringIO(text)))


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = []
    for x in fetch():
        if x["radius"].strip() and x["z"] != "0":
            z, n = int(x["z"]), int(x["n"])
            rows.append((z, n, z + n, x["symbol"], x["radius"], x["unc_r"]))
    rows.sort()
    assert len(rows) == 908, len(rows)
    look = {(z, n): r for z, n, _, _, r, _ in rows}
    assert look[(2, 2)] == "1.6755" and look[(82, 126)] == "5.5012" and look[(92, 146)] == "5.8571"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Nuclear charge radii (Angeli and Marinova 2013, ADNDT 99, 69), from IAEA LiveChart ground states,"
                " by data/Q1/charge-radii/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Z", "N", "A", "symbol", "R_fm", "unc_fm"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the file of the IAEA")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/charge-radii.csv\n")
    print(f"{len(rows)} nuclides, Z from {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    main()
