"""F6, Chapter 7, Hypothesis tests: the numbers of the chapter and the helpers of its figures.

The scan of the CMS events, the toys and the p-values of toys come from the simulation higgs4l, whose output is in
sims/F6/higgs4l/out: the same functions and seeds as the Go package examples/F6/hyptest, whose tests check the
numbers that the text prints. The Poisson and normal probabilities are computed here again, and the asserts check
them against the values of the text.
"""
import csv
import json
import math
import os

import numpy as np

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "sims", "F6", "higgs4l", "out")


def table(name):
    """The columns of a CSV file of the simulation, as arrays of floats, without its comment line."""
    with open(os.path.join(OUT, name), encoding="ascii") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


with open(os.path.join(OUT, "summary.json"), encoding="ascii") as fh:
    SUMMARY = json.load(fh)
WINDOW, SCAN, TOYS, CRIT = SUMMARY["window"], SUMMARY["scan"], SUMMARY["toys"], SUMMARY["critical"]

B, N, S = 4.2, 12, 8.0  # the background, the count and the signal of the text


def poisson(k, mu):
    """The probability of k counts when the mean is mu."""
    if k < 0:
        return 0.0
    return math.exp(k * math.log(mu) - mu - math.lgamma(k + 1))


def tail(k, mu):
    """The probability of k or more counts when the mean is mu."""
    if k <= 0:
        return 1.0
    return sum(poisson(j, mu) for j in range(k, k + 200))


def pval(z):
    """The one-sided p-value 1 - Phi(z)."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def zval(p):
    """The significance of the one-sided p-value p, by bisection on pval."""
    lo, hi = -10.0, 40.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if pval(mid) > p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def gauss(x, mu=0.0):
    """The normal density of width 1 and mean mu."""
    return math.exp(-0.5 * (x - mu) ** 2) / math.sqrt(2 * math.pi)


def critical(b, alpha):
    """The smallest count whose p-value on b is at most alpha."""
    c = int(b)
    while tail(c, b) > alpha:
        c += 1
    return c


# the numbers of the text
assert round(tail(N, B), 7) == 0.0013739 and WINDOW["p"] == 0.0013739 and WINDOW["z"] == 2.9946
assert round(zval(tail(N, B)), 4) == 2.9946 and round((N - B) / math.sqrt(B), 3) == 3.806 == WINDOW["z_gauss"]
assert (WINDOW["events"], WINDOW["sidebands"]) == (12, 14)
assert (SCAN["m"], SCAN["n"], SCAN["b"], SCAN["p"], SCAN["z"]) == (123, 13, 3.9, 0.0002156, 3.52)
assert (TOYS["hits"], TOYS["p"], TOYS["error"]) == (1341, 0.001341, 0.000037)
assert [critical(B, a) for a in (0.05, pval(3), pval(5))] == [9, 13, 19]
assert (CRIT["c_0.05"], CRIT["c_3sigma"], CRIT["c_5sigma"]) == (9, 13, 19)
assert (CRIT["power_0.05"], CRIT["power_3sigma"], CRIT["power_5sigma"]) == (0.8576, 0.4469, 0.0428)
assert round(tail(9, B), 5) == 0.02793 and round(tail(9, B + S), 4) == 0.8576
assert [round(pval(z), 7) for z in (1, 2, 3)] == [0.1586553, 0.0227501, 0.0013499]
assert round(pval(5) * 1e7, 3) == 2.867 and round(zval(1.7e-9), 1) == 5.9


def hbar(c, f, x0, x1, n, color="ink", k=0.7, base=0.0):
    """A bar of a histogram from x0 to x1 with the height n above base, in the frame f."""
    if n > base:
        c.polygon([f(x0, base), f(x1, base), f(x1, n), f(x0, n)], color=color, width=style.CTRL, fill=tint(color, k))
