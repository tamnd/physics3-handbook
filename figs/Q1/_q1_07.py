"""Q1, Chapter 7, Sections 1 to 3: the data and the shared numbers of the figures of part A.

The tables come from the extracts of the data sets of the chapter in data/Q1/ (rutherford1900-thoron,
rutherford1910-counts, nubase2020). The fit of the thoron currents is the one of xp:dcy-thoron: a least squares
line through ln I against t, with equal weights.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "Q1")


def rows(name: str, file: str) -> list[dict]:
    """The rows of data/Q1/<name>/extract/<file>.csv as dictionaries of strings (comment lines start with #)."""
    with open(os.path.join(DATA, name, "extract", file + ".csv")) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def fit_line(xs, ys) -> tuple[float, float]:
    """The intercept and the slope of the least-squares line."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sxx
    return my - b * mx, b


def poisson(k: int, mu: float) -> float:
    """The Poisson probability of k counts for the mean mu, eq:dcy-poisson."""
    return math.exp(k * math.log(mu) - mu - math.lgamma(k + 1))


def binomial(k: int, n: int, p: float) -> float:
    """The binomial probability of k decays among n nuclei, eq:dcy-binomial."""
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k) if k <= n else 0.0


# Rutherford's thoron currents of 1900 (Table III) and the fit of xp:dcy-thoron
THORON = [(float(r["t_s"]), float(r["current"])) for r in rows("rutherford1900-thoron", "table3")]
TH_T = [t for t, _ in THORON]
TH_I = [i for _, i in THORON]
TH_A, TH_B = fit_line(TH_T, [math.log(i) for i in TH_I])
TH_HALF = math.log(2) / -TH_B
TH_RES = [math.log(i) - (TH_A + TH_B * t) for t, i in THORON]
assert len(THORON) == 8 and f"{TH_B:.5f}" == "-0.01145" and f"{TH_HALF:.1f}" == "60.6"
assert [f"{r:.3f}" for r in TH_RES] == ["0.075", "0.025", "0.112", "-0.044", "-0.117", "-0.224", "-0.006", "0.178"]

# The half-life of thoron (radon-220) today, from NUBASE2020
RN220 = [r for r in rows("nubase2020", "nubase2020") if r["A"] == "220" and r["Z"] == "86"][0]
RN220_HALF = float(RN220["half_life_s"])
assert f"{RN220_HALF:.1f}" == "55.6"

# The counts of Rutherford, Geiger and Bateman (1910): the four parts and their sum, k = 0 to 14
COUNTS = {r["row"]: r for r in rows("rutherford1910-counts", "table")}
PARTS = ["I", "II", "III", "IV"]
OBS = [int(COUNTS["sum"][f"k{k}"]) for k in range(15)]
N_INT, N_PART = 2608, 10097
MU = N_PART / N_INT
assert sum(OBS) == N_INT and sum(k * o for k, o in enumerate(OBS)) == N_PART and f"{MU:.4f}" == "3.8715"
# the twelve classes of the chi-squared test: k = 0 to 10 and k >= 11
O12 = OBS[:11] + [sum(OBS[11:])]
P12 = [poisson(k, MU) for k in range(11)]
P12.append(1 - sum(P12))
E12 = [N_INT * p for p in P12]
CHI_TERMS = [(o - e) ** 2 / e for o, e in zip(O12, E12, strict=True)]
CHI2 = sum(CHI_TERMS)
assert [f"{t:.2f}" for t in CHI_TERMS] == ["0.13", "0.25", "1.42", "0.00", "1.09", "0.52", "1.42", "0.02", "7.78",
                                          "0.17", "0.15", "0.01"]
assert f"{CHI2:.2f}" == "12.96" and O12[-1] == 6 and f"{E12[-1]:.2f}" == "5.80"
PART_N = [int(COUNTS[p]["intervals"]) for p in PARTS]
PART_MEAN = [int(COUNTS[p]["particles"]) / int(COUNTS[p]["intervals"]) for p in PARTS]
PART_SD = [math.sqrt(MU / n) for n in PART_N]
assert PART_N == [792, 596, 632, 588] and [f"{m:.2f}" for m in PART_MEAN] == ["4.01", "3.92", "3.75", "3.76"]
assert f"{min(PART_SD):.3f}" == "0.070" and f"{max(PART_SD):.3f}" == "0.081"


def bar(c, g, x: float, w: float, h: float, color: str = "series1", base: float = 0.0, k: float = 0.45):
    """A bar of the plot g (a physics.Frame) from base to h, centred at x and w wide in data units."""
    pts = [g(x - w / 2, base), g(x + w / 2, base), g(x + w / 2, h), g(x - w / 2, h)]
    c.region(pts, color=color, k=k, edge=color, width=0.5)
