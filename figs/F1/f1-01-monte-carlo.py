"""F1, Chapter 1, fig:fer-monte-carlo. A simulation of the estimate of the tuners: 10 000 runs, in each of which the
logarithm of each of the four guesses is drawn from a normal distribution around the guess with its own spread.

The histogram of N has bins of 0.1 in log10 N. The band is the range N/f_N to N f_N of eq:fer-spread-sum, and the dashed
lines are the worst case. The draws are simulated, with a fixed seed, so the figure is the same at each build.
"""

import math
import random

from phb.figlib import WIDE, figure, tint

from _f1_01 import F_N, N_TUNERS, S_TUNERS, Frame, big

RUNS, SEED, BIN = 10000, 1945, 0.1
WORST = math.exp(sum(S_TUNERS))

rng = random.Random(SEED)
LOGS = [math.log(N_TUNERS) + sum(rng.gauss(0.0, s) for s in S_TUNERS) for _ in range(RUNS)]
INSIDE = sum(1 for v in LOGS if abs(v - math.log(N_TUNERS)) <= math.log(F_N)) / RUNS
BEYOND = sum(1 for v in LOGS if abs(v - math.log(N_TUNERS)) > math.log(WORST)) / RUNS
assert abs(INSIDE - 0.68) < 0.02 and abs(BEYOND - 1 / 15) < 0.01

K0, K1 = 1.0, 3.4                        # log10 N from 10 to about 2500
COUNTS = [0] * round((K1 - K0) / BIN)
for v in LOGS:
    j = math.floor((v / math.log(10) - K0) / BIN)
    if 0 <= j < len(COUNTS):
        COUNTS[j] += 1
assert max(COUNTS) < 1100

ALT = ("A histogram of 10 000 simulated values of the number of tuners, on a log axis from 10 to 2500, with the count "
       "of runs in each bin up to about 1000. The bars form a hump that peaks near 157. A shaded band covers 59 to "
       "414, which holds most of the hump. Dashed vertical lines at 26 and 940 mark the worst case, and few bars lie "
       "beyond them.")


@figure("f1-01-monte-carlo", size=(WIDE, 2.4), alt=ALT)
def monte_carlo(c):
    f = Frame(c, (10, 10**K1), (0, 1100), (0, 0, 3.35, 1.8), logx=True)
    f.axes(xlabel="number of tuners", ylabel="runs in a bin", xticks=[10, 100, 1000],
           xticklabels=["10", "100", "1000"], yticks=[0, 500, 1000], grid=False)
    lo, hi = N_TUNERS / F_N, N_TUNERS * F_N
    c.region([f(lo, 0), f(hi, 0), f(hi, 1050), f(lo, 1050)], color="accent", k=0.88)
    for j, n in enumerate(COUNTS):
        x0, x1 = 10 ** (K0 + j * BIN), 10 ** (K0 + (j + 1) * BIN)
        if n:
            c.polygon([f(x0, 0), f(x1, 0), f(x1, n), f(x0, n)], fill=tint("accent", 0.45), color="accent",
                      width=0.4)
    for v in (N_TUNERS / WORST, N_TUNERS * WORST):
        f.vline(v, color="ink", width=0.7, dash="dashed", y1=1050)
    c.label(f(lo, 1050), f"{lo:.0f}", pos="above", gap=2)
    c.label(f(hi, 1050), f"{hi:.0f}", pos="above", gap=2)
    c.text(f(N_TUNERS * WORST * 1.1, 900), "worst case", pos="right")
    c.text(f(math.sqrt(lo * hi), 1300), f"{big(RUNS)} simulated runs".replace("\\,", " "), pos="center")
