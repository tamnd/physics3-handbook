"""Fetch the binding energy per nucleon of every nuclide from the Atomic Mass Evaluation 2020 (AME2020) for A1
Chapter 9 (How stars die): the curve of binding energy, and why fusion in stars stops at the iron peak.

Source, fetched on 2026-12-23:
   The file mass_1.mas20 of AME2020 (W. J. Huang, M. Wang, F. G. Kondev, G. Audi and S. Naimi, Chinese Physics C 45,
   030002 (2021); M. Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi, Chinese Physics C 45, 030003 (2021)),
   from the IAEA mirror of the Atomic Mass Data Center, https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt, or,
   if that fails, from the AMDC at IMP Lanzhou, https://amdc.impcas.ac.cn/masstables/Ame2020/mass_1.mas20. The two
   copies were the same file on the day of the fetch; the script checks its SHA-256.

What the script does (standard library only):
- Reads the fixed-format table after its header. The header gives the Fortran format
  a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5,1x,a2,f13.5,f11.5,1x,i3,1x,f13.6,f12.6
  for: control character, N-Z, N, Z, A, element, origin, mass excess and its uncertainty (keV), binding energy per
  nucleon and its uncertainty (keV), and so on. A '#' in place of the decimal point marks an estimated
  (non-experimental) value; the script reads it as a decimal point and sets estimated = 1.
- Checks N + Z = A and N - Z, and that the table has one row per nuclide.
- Writes extract/binding-energy-all.csv (every nuclide in the table) and extract/binding-energy-per-A.csv (for each
  A, the nuclide with the largest binding energy per nucleon), and prints the values for 2H, 4He, 12C, 16O, 56Fe,
  58Fe, 62Ni and 238U and the three most bound nuclides.

Run: python -I fetch.py  (the cache is $XDG_CACHE_HOME/physics3/binding-energy)
"""
import csv
import hashlib
import os
import socket
import time
import urllib.error
import urllib.request

URLS = ["https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt",
        "https://amdc.impcas.ac.cn/masstables/Ame2020/mass_1.mas20"]
NAME = "mass_1.mas20.txt"
SHA = "e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "binding-energy")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
SHOW = [(1, 2, "H"), (2, 4, "He"), (6, 12, "C"), (8, 16, "O"), (26, 56, "Fe"), (26, 58, "Fe"), (28, 62, "Ni"),
        (92, 238, "U")]

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download() -> bytes:
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        data = None
        for url in URLS:
            for attempt in range(3):
                try:
                    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                        data = r.read()
                    break
                except (urllib.error.URLError, OSError) as e:
                    print(f"{url}: {e}")
                    time.sleep(5 * (attempt + 1))
            if data is not None and hashlib.sha256(data).hexdigest() == SHA:
                break
        assert data is not None
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    assert hashlib.sha256(data).hexdigest() == SHA, ("the file changed", hashlib.sha256(data).hexdigest())
    return data


def num(field: str) -> tuple[float, bool]:
    s = field.strip()
    return float(s.replace("#", ".")), "#" in s


def clean(s: str) -> str:
    """The value as printed, with the # of an estimated value read as a decimal point (7111# gives 7111)."""
    return s.replace("#", ".").rstrip(".")


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    lines = download().decode("ascii").splitlines()
    assert any("Ame2020 atomic mass evaluation (II)" in l for l in lines[:20]), lines[:20]
    fmt = next(l for l in lines if l.strip().startswith("format"))
    assert "a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5" in fmt, fmt
    start = next(i for i, l in enumerate(lines) if l.startswith("1N-Z")) + 2
    rows = []
    for l in lines[start:]:
        if not l.strip():
            continue
        nz, n, z, a = (int(l[p:q]) for p, q in ((1, 4), (4, 9), (9, 14), (14, 19)))
        el = l[20:23].strip()
        ba, est1 = num(l[54:67])
        ua, est2 = num(l[68:78])
        assert n + z == a and n - z == nz, l
        rows.append((z, n, a, el, ba, ua, int(est1 or est2), l[54:67].strip(), l[68:78].strip()))
    assert len({(r[0], r[2]) for r in rows}) == len(rows)
    print(f"{len(rows)} nuclides, A = {rows[0][2]} to {rows[-1][2]}, {sum(r[6] for r in rows)} estimated")

    head = ["Z", "N", "A", "element", "binding_energy_per_nucleon_keV", "uncertainty_keV", "estimated"]
    with open(os.path.join(EXTRACT, "binding-energy-all.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        for r in rows:
            w.writerow([r[0], r[1], r[2], r[3], clean(r[7]), clean(r[8]), r[6]])
    best = {}
    for r in rows:
        if r[2] not in best or (r[4], r[0]) > (best[r[2]][4], best[r[2]][0]):
            best[r[2]] = r
    with open(os.path.join(EXTRACT, "binding-energy-per-A.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        for a in sorted(best):
            r = best[a]
            w.writerow([r[0], r[1], r[2], r[3], clean(r[7]), clean(r[8]), r[6]])
    print(f"{len(best)} values of A; the most bound per A is estimated for {sum(r[6] for r in best.values())}")

    index = {(r[0], r[2]): r for r in rows}
    for z, a, el in SHOW:
        r = index[(z, a)]
        assert r[3] == el, r
        most = "yes" if best[a] is r else f"no ({best[a][2]}{best[a][3]} is)"
        print(f"{a}{el}: B/A = {r[7]} +- {r[8]} keV (most bound of its A: {most})")
    top = sorted(rows, key=lambda r: -r[4])[:3]
    print("most bound per nucleon: " + ", ".join(f"{r[2]}{r[3]} {r[7]} +- {r[8]} keV" for r in top))

    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
