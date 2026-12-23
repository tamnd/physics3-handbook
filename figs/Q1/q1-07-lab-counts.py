"""Q1, Chapter 7, fig:dcy-lab-counts. SIMULATED: the sample record of lab:dcy-background-counts, drawn from a random
generator with a fixed seed, not a measurement. 180 intervals of 10 s with the Poisson mean 4.0 for the background,
then 90 intervals with the mean 7.6 with 200 g of potassium chloride under the tube.
(a) the counts of each interval against the time, with the mean of each run;
(b) the histogram of the 180 background counts and the Poisson law with their mean (eq:dcy-poisson)."""

import math
import random
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import bar, poisson  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels. Panel (a): dots of the counts in each interval of 10 seconds, from 0 to 15, against the time, from "
       "0 to 45 minutes. A dashed vertical line at 30 minutes is labelled salt in. Up to 30 minutes the dots scatter "
       "between 0 and 10 about a horizontal line labelled 3.84; after it they scatter between 2 and 15 about a line "
       "labelled 7.28. Panel (b): a bar chart of the number of intervals, from 0 to 45, against the count k, from 0 "
       "to 10. The bars rise to 43 at k equal to 4 and fall to 0 and 1 at 9 and 10. Dots for the Poisson law with "
       "the mean 3.844 scatter about the tops of the bars.")


def draw(rng, mu):
    """A Poisson count with the mean mu, by Knuth's product of uniform numbers."""
    stop, k, p = math.exp(-mu), 0, 1.0
    while True:
        p *= rng.random()
        if p <= stop:
            return k
        k += 1


RNG = random.Random(6)
BACK = [draw(RNG, 4.0) for _ in range(180)]
SALT = [draw(RNG, 7.6) for _ in range(90)]
MB, MS = sum(BACK) / 180, sum(SALT) / 90
VB = sum((n - MB) ** 2 for n in BACK) / 179
VS = sum((n - MS) ** 2 for n in SALT) / 89
HIST = [BACK.count(k) for k in range(11)]
assert (sum(BACK), sum(SALT), max(BACK), max(SALT)) == (692, 655, 10, 15)
assert f"{MB:.3f} {MS:.3f} {VB / MB:.2f} {VS / MS:.2f}" == "3.844 7.278 1.00 1.17"
assert max(HIST) == 43 and sum(HIST) == 180

# eq:dcy-chi2 in the classes 0 or 1, 2, 3, 4, 5, 6 and 7 or more, with the mean from the counts
CLASSES = [(0, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, None)]
OBS = [sum(1 for n in BACK if a <= n and (b is None or n <= b)) for a, b in CLASSES]
EXP = [180 * (sum(poisson(k, MB) for k in range(a, b + 1)) if b is not None else
              1 - sum(poisson(k, MB) for k in range(a))) for a, b in CLASSES]
CHI2 = sum((o - e) ** 2 / e for o, e in zip(OBS, EXP, strict=True))
assert f"{CHI2:.2f}" == "8.98" and min(EXP) > 5


@figure("q1-07-lab-counts", size=(FULL, 2.6), alt=ALT)
def lab_counts(c):
    g = ph.Frame(c, (0, 45), (0, 16), box=(0, 0, 3.6, 2.8))
    g.axes("t", "n", "min", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 5, 10, 15])
    for i, n in enumerate(BACK + SALT):
        g.point((i + 0.5) / 6, n, color="series1", r=0.9)
    c.segment(g(30, 0), g(30, 16), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(30, 16) + (-0.05, -0.05), "salt in", pos="below left")
    c.segment(g(0, MB), g(30, MB), color="ink", width=style.VECTOR)
    c.segment(g(30, MS), g(45, MS), color="ink", width=style.VECTOR)
    c.label(g(15, MB) + (0, 0.05), f"{MB:.2f}", pos="above", halo=True)
    c.label(g(37.5, MS) + (0, 0.05), f"{MS:.2f}", pos="above", halo=True)
    c.text(g(0, 16) + (0.15, 0.1), "(a)", pos="below right")
    h = ph.Frame(c, (-0.7, 10.7), (0, 45), box=(5.1, 0, 8.4, 2.8))
    h.axes("k", r"\mathrm{intervals}", xticks=range(0, 11, 2), yticks=[0, 10, 20, 30, 40])
    for k, m in enumerate(HIST):
        bar(c, h, k, 0.7, m, color="series1")
        h.point(k, 180 * poisson(k, MB), color="ink", r=1.6)
    c.text(h(10.7, 45) + (-0.05, 0.1), "(b)", pos="below left")
