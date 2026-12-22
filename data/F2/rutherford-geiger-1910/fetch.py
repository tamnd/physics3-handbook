"""Write the extract of the counts of alpha particles of Rutherford, Geiger and Bateman (1910), and check it.

Source: E. Rutherford, H. Geiger and H. Bateman, "The probability variations in the distribution of alpha particles",
The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, series 6, 20 (118), 698-707 (1910),
doi:10.1080/14786441008636955. Rutherford and Geiger counted the scintillations of alpha particles from a polonium
source on a zinc sulphide screen, in 2608 intervals of one eighth of a minute (7.5 s). Their table gives, for each
number of particles k from 0 to 14, the number of intervals in which k particles arrived. Bateman's note in the same
paper gives the law, now called the Poisson distribution, that the table is compared with.

The paper gives its results as a printed table, not as a data file, so there is nothing to download as data. The 15
numbers below were typed from the table. The checks hold them to the totals of the paper: 2608 intervals and 10 097
particles.

Run: python fetch.py           writes extract/counts.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("counts.csv", "conditions.json")

# the number of intervals of 7.5 s in which k alpha particles were counted, k = 0, 1, ..., 14
INTERVALS = [57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1]

CONDITIONS = {
    "source": "Rutherford, Geiger and Bateman 1910, Phil. Mag. (6) 20, 698-707, doi:10.1080/14786441008636955",
    "quantity": "the number of alpha particles counted in an interval of 7.5 s, and the number of such intervals",
    "apparatus": "scintillations of alpha particles from a polonium source on a zinc sulphide screen, counted by eye",
    "interval_s": 7.5,
    "intervals": sum(INTERVALS),
    "particles": sum(k * n for k, n in enumerate(INTERVALS)),
    "columns": {"k": "number of alpha particles in an interval", "intervals": "number of intervals with k particles"},
    "rows": len(INTERVALS),
}


def table() -> str:
    lines = ["k,intervals"]
    lines += [f"{k},{n}" for k, n in enumerate(INTERVALS)]
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(INTERVALS) == 15
    assert sum(INTERVALS) == 2608, "the intervals of the paper"
    assert sum(k * n for k, n in enumerate(INTERVALS)) == 10097, "the particles of the paper"
    mean = 10097 / 2608
    assert abs(mean - 3.87) < 0.005, "the mean of the paper"


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "counts.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "counts.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{sum(INTERVALS)} intervals, {CONDITIONS['particles']} particles, mean {CONDITIONS['particles'] / sum(INTERVALS):.4f}")
