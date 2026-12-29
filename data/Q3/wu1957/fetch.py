"""Write the extract of the counting rates of Wu and others (1957), for the two directions of the field.

Source: C. S. Wu, E. Ambler, R. W. Hayward, D. D. Hoppes and R. P. Hudson, "Experimental Test of Parity Conservation in Beta Decay",
Physical Review 105, 1413-1415 (1957), doi:10.1103/PhysRev.105.1413, Figure 2, lowest part. The paper prints points and no table. They
were read by eye on 2026-12-29 from a copy of the figure in the slides of a journal club (twiki.cern.ch, ICJournalClub, JC_Parity_Wu.pdf).
The rates are divided by the rate of the warm crystal. The reading error is about 0.01 in the rate and 0.2 minutes in the time.

Run: python3 -I fetch.py           writes extract/rates.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "rates.csv"

# direction of the field (up = towards the counter), time in minutes, rate divided by the warm rate
TABLE = [
    ("down", "0.9", "1.182"),
    ("down", "2.6", "1.135"),
    ("down", "4.4", "1.106"),
    ("down", "6.0", "0.988"),
    ("down", "7.8", "1.012"),
    ("down", "9.5", "1.003"),
    ("down", "11.2", "1.037"),
    ("down", "13.0", "1.004"),
    ("down", "16.0", "0.994"),
    ("down", "17.7", "0.966"),
    ("up", "0.8", "0.816"),
    ("up", "2.4", "0.859"),
    ("up", "4.0", "0.88"),
    ("up", "5.8", "0.97"),
    ("up", "7.4", "1.007"),
    ("up", "9.1", "0.99"),
    ("up", "11.0", "1.02"),
    ("up", "12.7", "1.005"),
    ("up", "15.7", "0.987"),
    ("up", "17.4", "0.993"),
]


def text() -> str:
    out = ["# Wu et al. (1957), Phys. Rev. 105, 1413, Fig. 2: rate of the electrons divided by the warm rate, read by eye", "field,time_min,rate"]
    out += [",".join(row) for row in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    rate = {f: [float(r) for g, _, r in TABLE if g == f] for f in ("up", "down")}
    assert rate["up"][0] < 0.85 and rate["down"][0] > 1.15            # the cold crystal: fewer electrons along the spin
    assert all(abs(r - 1) < 0.05 for v in rate.values() for r in v[4:])  # the warm crystal: no difference
    t = text()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = sums.get("extract/" + FILE) != sha(t) or open(os.path.join(OUT, FILE)).read() != t
        print("bad:", [FILE] if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, FILE), "w") as fh:
        fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write(f"{sha(t)}  extract/{FILE}\n")
    print("wrote", FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
