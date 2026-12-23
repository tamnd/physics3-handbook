"""Write the extract of the table of Rutherford and Geiger (1910), alpha particles counted in intervals of 7.5 s,
with its four parts, and check it.

Source: E. Rutherford, H. Geiger and H. Bateman, "The probability variations in the distribution of alpha
particles", The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, series 6, 20 (118),
698-707 (1910), doi:10.1080/14786441008636955. The values were typed from a scan of volume 20 at the Internet
Archive (item londonedinburg6201910lond; page 701, printed sideways, is the leaf n760) on 2026-12-23 and read twice
against the scan.

The table (page 701): for each number k of alpha particles from 0 to 14, the number of intervals of 1/8 minute
that held k particles, for the four parts I to IV of the tape, their sum, and the "theoretical values" of Bateman's
law with the mean 3.87. For each part the table also gives the number of particles, the number of intervals and the
average. The data set rutherford-geiger-1910 of F2 holds the sum alone; this extract adds the four parts, which
were counted on different days, and the printed theoretical values.

The printed theoretical values for k = 13 and 14 are 4 and 1, while Bateman's law gives 0.4 and 0.1 (2608 times
the Poisson probability with the mean 3.87); the decimal points are missing in the print. The extract keeps the
printed digits and states this in conditions.json.

Run: python3 -I fetch.py           writes extract/table.csv, extract/conditions.json and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("table.csv", "conditions.json")

# row, the numbers of intervals with k = 0 ... 14 particles, particles, intervals, average (as printed)
ROWS = [
    ("I", [15, 56, 106, 152, 170, 122, 88, 50, 17, 12, 3, 0, 0, 1, 0], 3179, 792, "4.01"),
    ("II", [17, 39, 88, 116, 120, 98, 63, 37, 4, 9, 4, 1, 0, 0, 0], 2334, 596, "3.92"),
    ("III", [15, 56, 97, 139, 118, 96, 60, 26, 18, 3, 3, 1, 0, 0, 0], 2373, 632, "3.75"),
    ("IV", [10, 52, 92, 118, 124, 92, 62, 26, 6, 3, 0, 2, 0, 0, 1], 2211, 588, "3.76"),
    ("sum", [57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1], 10097, 2608, "3.87"),
]
THEORY = [54, 210, 407, 525, 508, 394, 254, 140, 68, 29, 11, 4, 1, 4, 1]       # as printed

CONDITIONS = {
    "source": "Rutherford, Geiger and Bateman 1910, Phil. Mag. (6) 20, 698-707, doi:10.1080/14786441008636955",
    "scan": "archive.org item londonedinburg6201910lond, page 701 (leaf n760)",
    "interval_s": 7.5,
    "apparatus": "a small disk coated with polonium in an exhausted tube closed by a zinc sulphide screen; "
                 "scintillations on about 1 square millimetre counted by eye through a microscope and recorded by "
                 "hand on a chronograph tape with time marks every half minute (pages 699-700)",
    "duration": "5 days; the polonium was moved daily closer to the screen to keep the rate nearly constant",
    "per_day": "about 2000 scintillations a day were counted, 10 000 in all",
    "parts": "the tape was measured in four parts, rows I to IV (page 702)",
    "theory": "Bateman's law with the mean 3.87, printed under the sums",
    "printed_value_off": "theoretical values for k = 13 and 14 are printed as 4 and 1; the law gives 0.4 and 0.1",
    "columns": {"row": "part of the tape I to IV, the sum, or the printed theory",
                "k0 ... k14": "number of intervals with k particles", "particles": "particles counted",
                "intervals": "number of intervals", "average": "average number per interval, as printed"},
}


def verify() -> None:
    sums = [sum(c) for c in zip(*(r[1] for r in ROWS[:4]), strict=True)]
    assert sums == ROWS[4][1]
    for _, n, parts, ints, avg in ROWS:
        assert sum(n) == ints and sum(k * x for k, x in enumerate(n)) == parts
        assert f"{parts / ints:.2f}" == avg
    mu = 3.87                                   # the mean that the paper uses for the theory
    pred = [2608 * math.exp(-mu) * mu ** k / math.factorial(k) for k in range(15)]
    # the printed values agree with the law to within 1 (k = 1 is printed 210 against 210.5)
    assert all(abs(p - t) <= 1 for p, t in zip(pred[:13], THEORY[:13], strict=True))
    assert [f"{p:.1f}" for p in pred[13:]] == ["0.4", "0.1"]


def texts() -> dict[str, str]:
    head = "row," + ",".join(f"k{k}" for k in range(15)) + ",particles,intervals,average\n"
    body = "".join(f"{r},{','.join(map(str, n))},{p},{i},{a}\n" for r, n, p, i, a in ROWS)
    body += "theory," + ",".join(map(str, THEORY)) + ",,,\n"
    return {"table.csv": head + body, "conditions.json": json.dumps(CONDITIONS, indent=2) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    verify()
    t = texts()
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
