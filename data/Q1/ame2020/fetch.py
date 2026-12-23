"""Fetch the Atomic Mass Evaluation 2020: the masses and binding energies of the nuclides measured by experiment.

Source: the file mass_1.mas20 of AME2020 at the Atomic Mass Data Center, https://amdc.impcas.ac.cn/masstables/
Ame2020/mass_1.mas20. It is the table of M. Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi, "The AME 2020
atomic mass evaluation (II). Tables, graphs and references", Chinese Physics C 45, 030003 (2021),
doi:10.1088/1674-1137/abddaf. Fetched on 2026-12-23; the file is dated 3 March 2021.

The file has fixed columns (Fortran format a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5,1x,a2,f13.5,f11.5,
1x,i3,1x,f13.6,f12.6). A '#' in place of the decimal point marks an estimated value. The extract keeps only the
nuclides whose mass excess is measured, with Z, N, A, the symbol, the mass excess and its uncertainty (keV), the
binding energy per nucleon and its uncertainty (keV), and the atomic mass and its uncertainty (micro-u).
The free neutron (Z = 0) and the hydrogen atom (binding energy 0) are kept.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/ame2020.
"""
import csv
import hashlib
import os
import urllib.request

URL = "https://amdc.impcas.ac.cn/masstables/Ame2020/mass_1.mas20"
RAW_SHA = "e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ame2020")
OUT = os.path.join(HERE, "extract", "ame2020.csv")


def fetch() -> list[str]:
    path = os.path.join(RAW, "mass_1.mas20")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    assert hashlib.sha256(data).hexdigest() == RAW_SHA, "mass_1.mas20 is not the file of 3 March 2021"
    lines = data.decode("ascii").splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.startswith("1N-Z")) + 2
    return [ln for ln in lines[start:] if ln.strip()]


def parse(ln: str) -> tuple | None:
    me, me_u = ln[28:42].strip(), ln[42:54].strip()
    if "#" in me:
        return None
    n, z, a, el = int(ln[4:9]), int(ln[9:14]), int(ln[14:19]), ln[20:23].strip()
    ba, ba_u = ln[54:67].strip(), ln[68:78].strip()
    am = ln[106:109].strip() + ln[110:123].strip()
    am_u = ln[123:135].strip()
    assert n + z == a and "#" not in ba, ln
    return (z, n, a, el, me, me_u, ba, ba_u, am, am_u)


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = [r for r in (parse(ln) for ln in fetch()) if r]
    look = {(r[0], r[1]): r for r in rows}
    assert look[(2, 2)][6] == "7073.9156" and look[(26, 30)][6] == "8790.3563" and look[(28, 34)][6] == "8794.5555"
    assert float(look[(6, 6)][8]) == 12e6 and look[(92, 146)][8] == "238050786.936"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# AME2020 measured masses (Wang and others 2021, Chin. Phys. C 45, 030003; AMDC mass_1.mas20),"
                " by data/Q1/ame2020/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Z", "N", "A", "symbol", "mass_excess_keV", "mass_excess_unc_keV", "BA_keV", "BA_unc_keV",
                    "atomic_mass_micro_u", "atomic_mass_unc_micro_u"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else f"the extract changed: SHA-256 {digest}, before {old}")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/ame2020.csv\n")
    print(f"{len(rows)} measured nuclides, A from {rows[0][2]} to {max(r[2] for r in rows)}")


if __name__ == "__main__":
    main()
