"""F5, Chapter 4: shared numbers of the figures, from the code of examples/F5/diff.

forward, backward and central repeat Forward, Backward and Central of diff.go: each divides by the step between the
two floats it uses. richardson repeats Richardson. U is the unit round-off 2^-53, and BEST_F and BEST_C are the best
steps of BestForward and BestCentral for sin at 1. SPLITS are the 10 m splits of Bolt in the 100 m final of Berlin
2009, read from the data set berlin-2009-100m, with the reaction time at 0 m, and SPLIT_U is the uncertainty 0.02 s
of each time given with the data.
"""

import csv
import math
import pathlib

U = 2.0 ** -53
BEST_F = 2 * math.sqrt(U)
BEST_C = math.cbrt(3 * U * math.tan(1))
SPLIT_U = 0.02


def forward(f, x, h):
    xp = x + h
    return (f(xp) - f(x)) / (xp - x)


def backward(f, x, h):
    xm = x - h
    return (f(x) - f(xm)) / (x - xm)


def central(f, x, h):
    xp, xm = x + h, x - h
    return (f(xp) - f(xm)) / (xp - xm)


def richardson(f, x, h, n):
    t = []
    for i in range(n):
        row = [central(f, x, h)]
        for j in range(1, i + 1):
            row.append(row[j - 1] + (row[j - 1] - t[i - 1][j - 1]) / (4 ** j - 1))
        t.append(row)
        h /= 2
    return t


def _splits(athlete):
    root = pathlib.Path(__file__).resolve().parents[2]
    with open(root / "data/M1/berlin-2009-100m/extract/splits_10m.csv", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["athlete"] == athlete:
                keys = ["reaction_s"] + [f"t{10 * k}_s" for k in range(1, 11)]
                return [float(row[k]) for k in keys]
    raise KeyError(athlete)


SPLITS = _splits("Bolt")
MARKS = [10.0 * k for k in range(11)]
MID_V = [10 / (SPLITS[k + 1] - SPLITS[k]) for k in range(10)]
MID_U = [v * v * math.sqrt(2) * SPLIT_U / 10 for v in MID_V]

assert SPLITS[5] == 5.47 and round(MID_V[6], 2) == 12.35 and round(MID_U[4], 2) == 0.41
assert f"{BEST_F:.2e}" == "2.11e-08" and f"{BEST_C:.2e}" == "8.03e-06"
assert abs(richardson(math.sin, 1, 0.4, 5)[3][3] - math.cos(1)) < 3e-13  # Go: -2.39e-13
