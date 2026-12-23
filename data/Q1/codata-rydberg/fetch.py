"""Fetch the CODATA values of the Rydberg constant, the charge radius of the proton and the proton-electron mass ratio
of the seven adjustments from 1998 to 2022.

Source: the complete listings of the CODATA recommended values of the fundamental physical constants, NIST,
https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_YEAR.txt for 1998 to 2018 and
https://physics.nist.gov/cuu/Constants/Table/allascii.txt for 2022. Fetched on 2026-12-23.

The listings of 1998, 2002 and 2006 give a value with its standard uncertainty in the last digits, as 0.8750(68)
e-15; the later listings give the value and the uncertainty in two columns. The extract keeps, for each adjustment,
the Rydberg constant (1/m), the rms charge radius of the proton (fm; not in the listing of 1998) and the
proton-electron mass ratio, each with its standard uncertainty.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/codata-rydberg.
"""
import csv
import hashlib
import os
import re
import urllib.request

YEARS = (1998, 2002, 2006, 2010, 2014, 2018, 2022)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "codata-rydberg")
OUT = os.path.join(HERE, "extract", "codata-rydberg.csv")
NAMES = {"Rydberg constant": "R_inf", "proton rms charge radius": "r_p", "proton-electron mass ratio": "mp_me"}
SCALE = {"R_inf": 1.0, "r_p": 1e15, "mp_me": 1.0}       # r_p from m to fm


def url(year: int) -> str:
    if year == 2022:
        return "https://physics.nist.gov/cuu/Constants/Table/allascii.txt"
    return f"https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_{year}.txt"


def fetch(year: int) -> list[str]:
    path = os.path.join(RAW, f"allascii_{year}.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(url(year), headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = open(path, encoding="latin-1").read()
    assert f"{year}" in text[:400] and "Fundamental Physical Constants" in text[:400], path
    return text.splitlines()


def decimals(s: str) -> int:
    return len(s.split(".")[1]) if "." in s else 0


def number(field: str) -> tuple[str, int]:
    """A value of the listing without its spaces, as a decimal string, and its power of ten (e-15 gives -15)."""
    m = re.fullmatch(r"([0-9 .]+?)\s*(?:e([-+]?\d+))?", field.strip())
    assert m, field
    return m.group(1).replace(" ", ""), int(m.group(2) or 0)


def parse(line: str) -> tuple[float, float]:
    """The value and the standard uncertainty of a line of the listing, in the unit of the listing."""
    rest = line[60:].strip()
    m = re.fullmatch(r"([0-9 .]+)\((\d+)\)\s*(e[-+]?\d+)?\s*\S*", rest)
    if m:                                          # 1998 to 2006: 0.8750(68) e-15
        v = m.group(1).replace(" ", "")
        e = int(m.group(3)[1:]) if m.group(3) else 0
        return float(v) * 10.0 ** e, int(m.group(2)) * 10.0 ** (e - decimals(v))
    fields = re.split(r"\s{2,}", rest)             # 2010 on: value, uncertainty, unit
    (v, e), (u, f) = number(fields[0]), number(fields[1])
    return float(v) * 10.0 ** e, float(u) * 10.0 ** f


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for year in YEARS:
        got = {}
        for line in fetch(year):
            name = line[:60].strip()
            if name in NAMES:
                v, u = parse(line)
                k = NAMES[name]
                got[k] = (v * SCALE[k], u * SCALE[k])
        assert set(got) == set(NAMES.values()) - ({"r_p"} if year == 1998 else set()), (year, got)
        row = [year]
        for k, fmt in (("R_inf", "{:.6f}"), ("r_p", "{:.5f}"), ("mp_me", "{:.9f}")):
            row += [fmt.format(got[k][0]), fmt.format(got[k][1])] if k in got else ["", ""]
        out.append(row)
    assert out[-1][1:3] == ["10973731.568157", "0.000012"] and out[0][1:3] == ["10973731.568549", "0.000083"], out
    assert out[-1][3:5] == ["0.84075", "0.00064"] and out[2][3:5] == ["0.87680", "0.00690"], out
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# CODATA recommended values 1998 to 2022 from the NIST listings, by data/Q1/codata-rydberg/fetch.py;"
                " R_inf in 1/m, r_p in fm, mp_me a pure number, each with its standard uncertainty u\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "R_inf_per_m", "u_R_inf_per_m", "r_p_fm", "u_r_p_fm", "mp_me", "u_mp_me"])
        w.writerows(out)
    check(OUT, "extract/codata-rydberg.csv")
    for r in out:
        print(*r)


def check(path, name):
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        old = {n: h for h, n in (ln.split() for ln in open(sums) if ln.strip())}
    if name in old:
        print(f"{name} is as before" if old[name] == digest else
              f"{name} changed: SHA-256 {digest}, before {old[name]}; check the listings")
    else:
        with open(sums, "a") as f:
            f.write(f"{digest}  {name}\n")


if __name__ == "__main__":
    main()
