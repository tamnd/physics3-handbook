"""Fetch NUBASE2020: the half-lives and decay modes of the nuclides in their ground states.

Source: the file nubase_4.mas20 of NUBASE2020 at the Atomic Mass Data Center, https://amdc.impcas.ac.cn/masstables/
Ame2020/nubase_4.mas20. It is the table of F. G. Kondev, M. Wang, W. J. Huang, S. Naimi and G. Audi, "The NUBASE2020
evaluation of nuclear physics properties", Chinese Physics C 45, 030001 (2021), doi:10.1088/1674-1137/abddae.
Fetched on 2026-12-23.

The file has fixed columns, given in its header: A in columns 1-3, Z and the state i in 5-8 (i = 0 is the ground
state), the nuclide in 12-16, the half-life in 70-78, its unit in 79-80, its uncertainty in 82-88 and the decay modes
in 120-209. A '#' marks a value from systematics. The extract keeps the ground states whose half-life is a measured
number (no '#', no '<' or '>', not stable, not particle unstable), with A, Z, the symbol, the half-life, its unit and
uncertainty as printed, the half-life in seconds, and the decay modes. The year is 365.2422 days, as in NUBASE2020.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nubase2020.
"""
import csv
import hashlib
import os
import re
import urllib.request

URL = "https://amdc.impcas.ac.cn/masstables/Ame2020/nubase_4.mas20"
RAW_SHA = "1585a5eea86c5e17e90307c7e6e786d060049c4039e392a261ff6db977df9859"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nubase2020")
OUT = os.path.join(HERE, "extract", "nubase2020.csv")
YEAR = 365.2422 * 86400.0
UNIT = {"ys": 1e-24, "zs": 1e-21, "as": 1e-18, "fs": 1e-15, "ps": 1e-12, "ns": 1e-9, "us": 1e-6, "ms": 1e-3,
        "s": 1.0, "m": 60.0, "h": 3600.0, "d": 86400.0, "y": YEAR, "ky": 1e3 * YEAR, "My": 1e6 * YEAR,
        "Gy": 1e9 * YEAR, "Ty": 1e12 * YEAR, "Py": 1e15 * YEAR, "Ey": 1e18 * YEAR, "Zy": 1e21 * YEAR,
        "Yy": 1e24 * YEAR}


def fetch() -> list[str]:
    path = os.path.join(RAW, "nubase_4.mas20")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    assert hashlib.sha256(data).hexdigest() == RAW_SHA, "nubase_4.mas20 is not the file of NUBASE2020"
    return [ln for ln in data.decode("ascii").splitlines() if ln.strip() and not ln.startswith("#")]


def parse(ln: str) -> tuple | None:
    if ln[7] != "0":
        return None
    t, unit, dt = ln[69:78].strip(), ln[78:80].strip(), ln[81:88].strip()
    if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", t) or unit not in UNIT:
        return None
    a, z = int(ln[0:3]), int(ln[4:7])
    nuc = ln[11:16].strip()
    m = re.fullmatch(r"([0-9]+)([A-Za-z]+)", nuc)
    assert m and int(m.group(1)) == a, ln
    modes = ln[119:209].strip() if len(ln) > 119 else ""
    return (a, z, m.group(2), t, unit, dt, f"{float(t) * UNIT[unit]:.6g}", modes)


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = [r for r in (parse(ln) for ln in fetch()) if r]
    look = {(r[0], r[2]): r for r in rows}
    assert look[(14, "C")][3:6] == ("5.70", "ky", "0.03") and look[(220, "Rn")][3:6] == ("55.6", "s", "0.1")
    assert look[(238, "U")][3:6] == ("4.463", "Gy", "0.003") and look[(226, "Ra")][3:6] == ("1.600", "ky", "0.007")
    assert look[(131, "I")][3:6] == ("8.0249", "d", "0.0006") and look[(210, "Po")][3:5] == ("138.376", "d")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# NUBASE2020 ground-state half-lives (Kondev and others 2021, Chin. Phys. C 45, 030001; AMDC"
                " nubase_4.mas20), by data/Q1/nubase2020/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["A", "Z", "symbol", "half_life", "unit", "half_life_unc", "half_life_s", "decay_modes"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else f"the extract changed: SHA-256 {digest}, before {old}")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/nubase2020.csv\n")
    print(f"{len(rows)} ground states with a measured half-life")


if __name__ == "__main__":
    main()
