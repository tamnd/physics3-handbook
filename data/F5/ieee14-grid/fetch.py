"""Fetch the IEEE 14-bus test case of a power grid and write its buses, generators and branches as CSV files.

Source: the case file case14.m of MATPOWER 8.0 [Zimmerman et al. 2011], taken from the release tag on GitHub
(https://raw.githubusercontent.com/MATPOWER/matpower/8.0/data/case14.m). MATPOWER converted it in 2014 from the IEEE
Common Data Format file ieee14cdf.txt of the Power Systems Test Case Archive of the University of Washington
(https://labs.ece.uw.edu/pstca/), entered there by Rich Christie in August 1993 [Christie 1993]. The archive says that
the case "represents a portion of the American Electric Power System (in the Midwestern US) as of February, 1962".
It is a test case, not the present state of a live grid. Fetched on 2026-12-29.

The case has 14 buses, 5 generators (two that make real power, at buses 1 and 2, and three synchronous condensers
that only give reactive power) and 20 branches: 17 lines and 3 transformers, the branches with a ratio other than 0.
The base power is 100 MVA. The file also holds a solved AC power flow: the size and angle of the voltage at each bus.

The script keeps the file in a cache outside the repository, checks its SHA-256 against the value below, and writes
extract/buses.csv (bus, type 1 load, 2 generator, 3 reference; the load in MW and Mvar; the shunt in MW and Mvar at
1 per-unit; the voltage size in per-unit and the angle in degrees), extract/gens.csv (bus, real and reactive power
in MW and Mvar) and extract/branches.csv (from, to, resistance, reactance and total charging susceptance in
per-unit, and the ratio of a transformer, 0 for a line). The numbers are copied as written in the file.
SHA256SUMS holds the checksums of the extract.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/ieee14-grid.
"""
import csv
import hashlib
import os
import re
import urllib.request

URL = "https://raw.githubusercontent.com/MATPOWER/matpower/8.0/data/case14.m"
SHA = "2ffc4e1b734ae6c5e92dbe68b4e36010ed695a4bbcc4d065c74c4fbc39fcf3c1"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ieee14-grid")
TABLES = [  # name of the block in case14.m, file, header, columns kept (counted from 0)
    ("bus", "buses.csv", ["bus", "type", "pd_mw", "qd_mvar", "gs_mw", "bs_mvar", "vm_pu", "va_deg"],
     [0, 1, 2, 3, 4, 5, 7, 8]),
    ("gen", "gens.csv", ["bus", "pg_mw", "qg_mvar"], [0, 1, 2]),
    ("branch", "branches.csv", ["from", "to", "r_pu", "x_pu", "b_pu", "ratio"], [0, 1, 2, 3, 4, 8]),
]
SIZES = {"bus": 14, "gen": 5, "branch": 20}


def fetch() -> str:
    path = os.path.join(RAW, "case14.m")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == SHA, f"case14.m has the SHA-256 {digest}, not {SHA}: the file has changed"
    return data.decode("ascii")


def block(text: str, name: str) -> list:
    body = re.search(r"mpc\.%s = \[(.*?)\];" % name, text, re.S).group(1)
    rows = [ln.split(";")[0].split() for ln in body.strip().splitlines()]
    rows = [r for r in rows if r]
    assert len(rows) == SIZES[name], (name, len(rows))
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    text = fetch()
    assert "mpc.baseMVA = 100;" in text
    sums = []
    for name, out, header, cols in TABLES:
        rows = [[r[c] for c in cols] for r in block(text, name)]
        path = os.path.join(HERE, "extract", out)
        with open(path, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(rows)
        sums.append(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/{out}\n")
        if name == "branch":
            n = sum(1 for r in rows if float(r[5]) != 0)
            print(f"{len(rows)} branches: {len(rows) - n} lines and {n} transformers")
    load = sum(float(r[2]) for r in block(text, "bus"))
    made = sum(float(r[1]) for r in block(text, "gen"))
    print(f"load {load:.1f} MW, generation {made:.1f} MW, losses {made - load:.1f} MW")
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        print("the extract is as before" if open(path).read() == "".join(sums) else "the extract changed")
    else:
        with open(path, "w") as f:
            f.write("".join(sums))


if __name__ == "__main__":
    main()
