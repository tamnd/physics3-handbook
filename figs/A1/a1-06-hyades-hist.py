"""A1, Chapter 6, fig:dst-hyades-hist. The parallaxes of the 514 members of the Hyades that have one in Gaia DR3, as a
histogram in bins of 0.5 mas, with the mean, the band of its uncertainty and the lines one standard deviation away.

The members are those of Babusiaux and others (2018) with their DR3 parallaxes, from data/A1/gaia-dr3-hyades. The
mean is 21.210 mas, the standard deviation 2.444 mas and the uncertainty of the mean 2.444/sqrt(514) = 0.108 mas. Each
bar has the error bar sqrt(N) of a count. The program checks these numbers and the distance 1000/21.210 = 47.15 pc.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

P = np.array([s["parallax"] for s in k.hyades()])
N = len(P)
MEAN, SD = P.mean(), P.std(ddof=1)
SEM = SD / math.sqrt(N)
assert N == 514 and round(MEAN, 3) == 21.210 and round(SD, 3) == 2.444 and round(SEM, 3) == 0.108
assert round(1000 / MEAN, 2) == 47.15 and round(1000 / MEAN * SEM / MEAN, 2) == 0.24
EDGES = np.arange(15.5, 31.0, 0.5)
COUNTS = np.histogram(P, EDGES)[0]
assert COUNTS.sum() == N and COUNTS.max() == 64 and EDGES[COUNTS.argmax()] == 20.5

ALT = ("A histogram of the parallaxes of 514 stars of the Hyades in Gaia DR3, in bins of 0.5 milliarcseconds from "
       "15.5 to 31 mas, each bar with an error bar. The bars rise from 3 stars in the first bin to a peak of 64 stars "
       "from 20.5 to 21 mas, and fall to a few stars in each bin beyond 25 mas, with the last star near 30 mas. A "
       "solid line marks the mean, 21.21 mas, inside a narrow shaded band of plus or minus 0.11 mas, its uncertainty. "
       "Two dashed lines 2.44 mas on each side of the mean mark one standard deviation, the spread of the cluster.")


@figure("a1-06-hyades-hist", size=(FULL, 2.4), aspect="auto", alt=ALT)
def hyades_hist(c):
    x0, x1, y0, y1 = 15.0, 31.0, 0, 82
    ph.plot_frame(c, x0, x1, y0, y1, x=r"\varpi", y="N", xunit="mas", xticks=[16, 18, 20, 22, 24, 26, 28, 30],
                  yticks=[0, 20, 40, 60, 80])
    c.region([(MEAN - SEM, 0), (MEAN + SEM, 0), (MEAN + SEM, 76), (MEAN - SEM, 76)], color="accent")
    for lo, n in zip(EDGES[:-1], COUNTS):
        if n:
            c.path([(lo, 0), (lo, n), (lo + 0.5, n), (lo + 0.5, 0)], color="ink", width=0.7)
    ph.errorbars(c, EDGES[:-1][COUNTS > 0] + 0.25, COUNTS[COUNTS > 0], yerr=np.sqrt(COUNTS[COUNTS > 0]), r=0.0,
                 cap=2.0)
    c.path([(MEAN, 0), (MEAN, 76)], color="accent", width=0.6)
    for x in (MEAN - SD, MEAN + SD):
        c.path([(x, 0), (x, 76)], color="muted", width=0.8, dash="dashed")
    c.text((MEAN, 76), "mean and its uncertainty", pos="above", gap=2)
    c.brace((MEAN, 66), (MEAN + SD, 66), "", amplitude=3.0)
    c.text((MEAN + SD, 69), "one standard deviation", pos="right", gap=4, color="mutedtext")
