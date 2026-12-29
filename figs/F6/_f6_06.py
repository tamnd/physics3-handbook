"""F6, Chapter 6, Monte Carlo errors: the numbers of the chapter and the helpers of its figures.

The chains and the bootstrap samples come from the simulation bootstrap, whose output is in sims/F6/bootstrap/out:
the same functions and seeds as the Go package examples/F6/mcerr, whose tests check the numbers that the text
prints. The chain of the moving figure mce-blocks is repeated here with the same random numbers (mulberry32 and the
Box-Muller method). The asserts check the values of the text.
"""
import csv
import json
import math
import os

import numpy as np

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "sims", "F6", "bootstrap", "out")


def table(name):
    """The columns of a CSV file of the simulation, as arrays of floats, without its comment line."""
    with open(os.path.join(OUT, name), encoding="ascii") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    return {k: np.array([float(r[k]) if r[k] else math.nan for r in rows]) for k in rows[0]}


with open(os.path.join(OUT, "summary.json"), encoding="ascii") as fh:
    SUMMARY = json.load(fh)
AR, TUNED, TIMID, BOOT = SUMMARY["ar1"], SUMMARY["tuned"], SUMMARY["timid"], SUMMARY["bootstrap"]

# the numbers of the text
assert (AR["tau"], AR["window"], AR["tau_error"], AR["error"], AR["naive"]) == (9.278, 47, 0.125, 0.0042, 0.000974)
assert (TUNED["tau"], TUNED["window"], TUNED["error"], TUNED["effective"]) == (2.392, 12, 0.00789, 209055)
assert (TIMID["tau"], TIMID["window"], TIMID["error"], TIMID["effective"]) == (240.941, 1205, 0.0786, 2075)
assert (TUNED["mean"], TIMID["mean"], TUNED["acceptance"], TIMID["acceptance"]) == (13.0067, 12.9895, 0.4574, 0.9683)
assert (BOOT["mean"], BOOT["mean_boot"], BOOT["median"], BOOT["median_boot"]) == (2.024, 0.0134, 2.03, 0.0238)
assert (BOOT["ratio"], BOOT["ratio_boot"], BOOT["ratio_prop"]) == (2.0308, 0.0247, 0.0253)
assert (BOOT["ratio_q025"], BOOT["ratio_q975"], BOOT["median_q025"], BOOT["median_q975"]) == (1.9838, 2.0796, 1.99, 2.07)

# the periods of the long and the short pendulum, as in examples/F6/mcerr
LONG = [2.00, 2.09, 1.92, 2.10, 2.03, 1.95, 2.06, 1.98, 2.08, 1.99, 2.03, 2.07, 2.06, 2.00, 2.00]
SHORT = [1.02, 1.01, 0.92, 0.94, 1.00, 0.98, 1.02, 0.98, 0.98, 1.05, 1.07, 1.01, 0.99, 1.03, 0.95]
assert round(float(np.mean(LONG)), 4) == 2.024 and round(float(np.std(LONG, ddof=1)), 4) == 0.0529
assert round(float(np.mean(SHORT)), 4) == 0.9967 and round(float(np.std(SHORT, ddof=1)), 4) == 0.0405
assert np.median(LONG) == 2.03


def tau_ar1(phi):
    """The integrated time (1 + phi)/(2 (1 - phi)) of the AR(1) chain."""
    return (1 + phi) / (2 * (1 - phi))


def f_ar1(phi, b):
    """F(b), b times the variance of the mean of a block of b steps of the AR(1) chain with the variance 1."""
    if phi == 0:
        return 1.0
    return 2 * tau_ar1(phi) - 2 * phi * (1 - phi ** b) / (b * (1 - phi) ** 2)


assert round(f_ar1(0.9, 10), 2) == 7.28 and round(f_ar1(0.9, 100), 1) == 17.2 and round(f_ar1(0.9, 1000), 2) == 18.82


def mulberry(seed):
    """The generator mulberry32 of the moving figures, as a function that gives the next number in [0, 1)."""
    a = [seed & 0xFFFFFFFF]

    def imul(x, y):
        return (x * y) & 0xFFFFFFFF

    def rnd():
        a[0] = (a[0] + 0x6D2B79F5) & 0xFFFFFFFF
        q = a[0]
        q = imul(q ^ (q >> 15), q | 1)
        q ^= (q + imul(q ^ (q >> 7), q | 61)) & 0xFFFFFFFF
        return ((q ^ (q >> 14)) & 0xFFFFFFFF) / 4294967296
    return rnd


def blocks_chain(phi, n=4096, seed=20260601):
    """The AR(1) chain of the moving figure mce-blocks: n steps from the normal numbers of mulberry32 and the
    Box-Muller method, two to a pair of uniform numbers, with the first point the first normal number."""
    rnd = mulberry(seed)
    z = []
    for _ in range(n // 2):
        u1, u2 = 1 - rnd(), rnd()
        r = math.sqrt(-2 * math.log(u1))
        z += [r * math.cos(2 * math.pi * u2), r * math.sin(2 * math.pi * u2)]
    x, y, c = [], z[0], math.sqrt(1 - phi * phi)
    for i in range(n):
        if i > 0:
            y = phi * y + c * z[i]
        x.append(y)
    return np.array(x)


def block_err(x, b):
    """The error of the mean of x from the spread of its means of blocks of b steps."""
    nb = len(x) // b
    m = x[: nb * b].reshape(nb, b).mean(axis=1)
    return float(np.std(m, ddof=1) / math.sqrt(nb))


def hbar(c, f, x0, x1, n, color="ink", k=0.7):
    """A bar of a histogram from x0 to x1 with the height n, in the frame f."""
    if n > 0:
        c.polygon([f(x0, 0), f(x1, 0), f(x1, n), f(x0, n)], color=color, width=style.CTRL, fill=tint(color, k))
