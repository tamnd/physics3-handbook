"""Write the extract of the table of Urey, Brickwedde and Murphy (1932), the shifts of the Balmer lines of H2, and check it.

Source: H. C. Urey, F. G. Brickwedde and G. M. Murphy, "A hydrogen isotope of mass 2", Physical Review 39, 164-165
(1932), doi:10.1103/PhysRev.39.164. The values below were typed on 2026-12-23 from the transcription of the letter in
the Classic Chemistry collection of Carmen Giunta, Le Moyne College (https://web.lemoyne.edu/giunta/urey.html), and
read twice against it.

The table gives, for the lines H-alpha to H-delta, the shift from the line of ordinary hydrogen H1 to the line of the
isotope H2 that the authors calculated, and the mean observed shifts in three samples: ordinary hydrogen, a first
sample (the last fraction of six litres of liquid hydrogen evaporated at atmospheric pressure) and a second sample
(the last fraction of four litres evaporated a few millimetres of mercury above the triple point). The shifts are in
angstrom (0.1 nm), and the letter says that the lines could be measured within about 0.02 angstrom. An empty cell is
a line that the authors did not report. The value 1.119 for H-gamma in the first sample is kept as printed in the
transcription and noted: it is 0.06 angstrom below the other readings of H-gamma, three times the stated error, and it
equals the calculated shift of H-delta.

Run: python3 -I fetch.py           writes extract/shifts.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("shifts.csv",)
LINES = ("H-alpha", "H-beta", "H-gamma", "H-delta")
# the row of the table: label, then the shifts of H-alpha to H-delta in angstrom ("" for a line not reported)
TABLE = [
    ("calculated", "1.793", "1.326", "1.185", "1.119"),
    ("ordinary hydrogen", "", "1.346", "1.206", "1.145"),
    ("first sample", "", "1.330", "1.119", "1.103"),
    ("second sample", "1.820", "1.315", "1.176", ""),
]
NOTES = {("first sample", "H-gamma"): "as printed; 0.06 angstrom below the other readings of H-gamma"}


def text() -> str:
    out = ["# Shifts of the Balmer lines from H1 to H2 in Urey, Brickwedde and Murphy, Phys. Rev. 39, 164 (1932), by"
           " data/Q1/urey1932/fetch.py; angstrom; readings within about 0.02 angstrom",
           "line,n_upper,sample,shift_angstrom,note"]
    for label, *shifts in TABLE:
        for n, (line, s) in enumerate(zip(LINES, shifts), start=3):
            if s:
                out.append(f"{line},{n},{label},{s},{NOTES.get((label, line), '')}")
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(TABLE) == 4 and all(len(r) == 5 for r in TABLE)
    # the calculated shift is lambda (m_e/m_1 - m_e/m_2) to about 0.5 percent with the constants of 1931
    me_mp, me_md = 1 / 1836.152673426, 1 / 3670.482967655
    for n, s in zip(range(3, 7), TABLE[0][1:]):
        lam = 1 / (10973731.568157 / (1 + me_mp) * (1 / 4 - 1 / n ** 2)) * 1e10   # angstrom, vacuum
        assert abs(float(s) / (lam * (me_mp - me_md) / (1 + me_mp)) - 1) < 0.006, (n, s)
    t = {"shifts.csv": text()}
    assert t["shifts.csv"].count("\n") == 15
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
