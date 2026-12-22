"""Fetch the vibrational frequencies of carbon dioxide from the NIST Computational Chemistry Comparison and Benchmark
Database (CCCBDB).

Source: NIST Computational Chemistry Comparison and Benchmark Database, NIST Standard Reference Database Number 101,
Release 22, May 2022, edited by Russell D. Johnson III, https://cccbdb.nist.gov/. The page "Experimental data for
CO2 (Carbon dioxide)" (https://cccbdb.nist.gov/exp2x.asp?casno=124389&charge=0) lists the three vibrations of the
molecule with their fundamental and harmonic wave numbers, from G. Herzberg, Infrared and Raman Spectra of
Polyatomic Molecules (1945). Fetched on 2026-12-22.

The extract has, for each of the three modes, the number and the symmetry that the CCCBDB gives, the fundamental and
the harmonic wave number in cm^-1, the reference, the comment and the description (s-stretch, a-stretch or bend).
The CCCBDB numbers the antisymmetric stretch 2 and the bend 3; many books number them the other way round.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/co2-vibrations.
"""
import csv
import hashlib
import html
import os
import re
import urllib.request

URL = "https://cccbdb.nist.gov/exp2x.asp?casno=124389&charge=0"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "co2-vibrations")
OUT = os.path.join(HERE, "extract", "co2-modes.csv")


def fetch() -> str:
    path = os.path.join(RAW, "exp2x-124389.html")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="utf-8", errors="replace").read()


def cells(row: str) -> list[str]:
    out = []
    for c in re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S | re.I):
        t = re.sub(r"<[^>]+>", "", c)
        out.append(" ".join(html.unescape(t).replace("\xa0", " ").split()))
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    page = fetch()
    assert "CO<sub>2</sub>" in page and "Carbon dioxide" in page
    box = page[page.index("Vibrational levels"):]
    box = box[:box.index("</table>")]
    rows = [cells(r) for r in re.findall(r"<tr>(.*?)</tr>", box, flags=re.S | re.I)]
    rows = [r for r in rows if r and r[0].isdigit()]
    out = [(r[0], r[1], r[2], r[3], r[4], r[8], r[9]) for r in rows]
    assert [(r[0], r[2], r[3]) for r in out] == [("1", "1333", "1351"), ("2", "2349", "2396"), ("3", "667", "672")], out
    assert [r[6] for r in out] == ["CO2 s-stretch", "CO2 a-stretch", "bend"], out
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# The vibrations of CO2 from the NIST CCCBDB (SRD 101, Release 22; values of Herzberg 1945), by"
                " data/F3/co2-vibrations/fetch.py; wave numbers in cm^-1\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["mode", "symmetry", "fundamental_cm1", "harmonic_cm1", "reference", "comment", "description"])
        w.writerows(out)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the CCCBDB")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/co2-modes.csv\n")
    print(f"{len(out)} modes: " + ", ".join(f"{r[6]} {r[2]}" for r in out))


if __name__ == "__main__":
    main()
