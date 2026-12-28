"""Write the rotational lines of carbon monoxide and of two more molecules (Q2 Chapter 7, angular momentum).

Source: H. M. Pickett, R. L. Poynter, E. A. Cohen, M. L. Delitsky, J. C. Pearson and H. S. P. Mueller, "Submillimeter,
millimeter, and microwave spectral line catalog", J. Quant. Spectrosc. Radiat. Transfer 60, 883 (1998); the files
c028001.cat (CO), c027001.cat (HCN) and c044001.cat (CS) of https://spec.jpl.nasa.gov/ftp/pub/catalog/. Read on
2026-12-28. Each row of a file has fixed columns: the frequency in MHz, its error in MHz, the logarithm of the strength
at 300 K, the kind of molecule, the energy of the lower level in 1/cm, the weight of the upper level, the number of the
molecule (negative if the frequency is measured, positive if it is calculated), a code, and the quantum numbers.

The extract has two files:
- co.csv: the first 15 lines of 12C16O with the upper quantum number l, the frequency, its error, the energy of the
  lower level, and whether the frequency is measured;
- others.csv: the first 5 lines of HCN and the first 7 of CS. The lines of HCN are groups of close lines, and the file
  has the mean frequency of each group, weighted with the strengths, to 0.1 MHz.

Run: python3 -I fetch.py           downloads the three files to the cache, writes extract/ and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library. The cache is $XDG_CACHE_HOME/physics3/jpl-co-rotation.
"""
import hashlib
import os
import sys
import urllib.request

URL = "https://spec.jpl.nasa.gov/ftp/pub/catalog/"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "jpl-co-rotation")
FILES = {"CO": "c028001.cat", "HCN": "c027001.cat", "CS": "c044001.cat"}
HEAD = "# JPL Molecular Spectroscopy Catalog, read on 2026-12-28: "


def lines(name: str):
    """(upper l, frequency, error, log strength, lower energy, tag) of each row, for molecules with one number l."""
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, FILES[name])
    if not os.path.exists(path):
        req = urllib.request.Request(URL + FILES[name], headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    for row in open(path, encoding="ascii"):
        yield (int(row[55:57]), row[0:13].strip(), row[13:21].strip(), float(row[21:29]), row[31:41].strip(), int(row[44:51]))


def tables() -> dict:
    co = [r for r in lines("CO") if r[0] <= 15]
    assert [r[0] for r in co] == list(range(1, 16)) and co[0][1] == "115271.2018" and co[2][1] == "345795.9899"
    out = [HEAD + "carbon monoxide, 12C16O", "l_upper,frequency_MHz,error_MHz,lower_energy_per_cm,kind"]
    out += [f"{r[0]},{r[1]},{r[2]},{r[4]},{'measured' if r[5] < 0 else 'calculated'}" for r in co]
    more = [HEAD + "HCN and CS", "molecule,l_upper,frequency_MHz"]
    for name, last in (("HCN", 5), ("CS", 7)):
        for n in range(1, last + 1):
            group = [(float(r[1]), 10 ** r[3]) for r in lines(name) if r[0] == n and float(r[1]) < 1e6]
            more.append(f"{name},{n},{sum(f * s for f, s in group) / sum(s for _, s in group):.1f}")
    return {"co.csv": "\n".join(out) + "\n", "others.csv": "\n".join(more) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f, s in sums.items() if sha(open(os.path.join(HERE, f)).read()) != s]
        print("bad:", bad or "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    made = tables()
    for f, t in made.items():
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write("".join(f"{sha(t)}  extract/{f}\n" for f, t in made.items()))
    print("wrote", ", ".join(made))
    return 0


if __name__ == "__main__":
    sys.exit(main())
