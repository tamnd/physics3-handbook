"""F2, Chapter 4, fig:dis-lab-results. The simulated readings of the lab (_f2_04, seed 20261223).

(a) The 10 000 accelerometer readings as a density in bins 0.0025 m/s^2 wide, with the Gaussian of their mean
9.80582 m/s^2 and s = 0.01275 m/s^2. (b) The counts of readings more than 2s above the mean in 100 blocks of 100, as
the fraction of blocks with each count, with the Poisson probabilities of the mean 2.10 as dots. (c) The counts of
clicks in 60 intervals of 10 s on the jar, as fractions, with the Poisson
probabilities of the mean 17.68 as dots. The numbers are asserted in _f2_04.
"""

import numpy as np

from _f2_04 import ACC, ACC_MEAN, ACC_S, BLOCKS, JAR, gauss, hbar, poisson, steps

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EDGES = np.round(np.arange(9.75, 9.86 + 1e-9, 0.0025), 4)
DENS = np.histogram(ACC, bins=EDGES)[0] / (ACC.size * 0.0025)
B_FRAC = np.bincount(BLOCKS, minlength=8) / BLOCKS.size
B_MEAN = float(BLOCKS.mean())
J_FRAC = np.bincount(JAR, minlength=36) / JAR.size
J_MEAN = float(JAR.mean())
assert round(B_MEAN, 2) == 2.10 and round(J_MEAN, 2) == 17.68 and DENS.max() < 36
assert J_FRAC.max() < 0.2 and JAR.min() >= 6 and JAR.max() <= 32

ALT = ("Simulated data, in three panels. (a) A histogram of acceleration from 9.76 m/s^2 to 9.85 m/s^2 drawn as a "
       "density, with a bell curve over it that the bars follow. (b) Bars of the fraction of blocks against the "
       "count from 0 to 7, highest at 2 near 0.29, with a dot near the top of each bar. (c) Bars of the fraction of "
       "intervals against the count from 5 to 35, scattered about a bell of dots that peaks near 0.095 at 17.")


@figure("f2-04-lab-results", size=(FULL, 2.1), panels=3, share=False, ratios=(1.15, 0.85, 1.1), alt=ALT)
def lab_results(a, b, c):
    f = ph.Frame(a, (9.75, 9.86), (0, 36), box=(0, 0, 1.9, 1.7))
    f.axes("a", "", "m/s^2", "", xticks=(9.78, 9.82), yticks=(0, 10, 20, 30), grid=False, over=0.1)
    steps(a, f, EDGES, DENS)
    f.curve(lambda x: gauss(x, ACC_MEAN, ACC_S), 9.75, 9.86, color="accent", width=style.CURVE)
    a.caption = "readings at rest"
    g = ph.Frame(b, (-0.6, 7.6), (0, 0.32), box=(0, 0, 1.4, 1.7))
    g.axes("k", "", "", "", xticks=range(0, 8, 2), yticks=(0, 0.1, 0.2, 0.3), grid=False, over=0.1)
    for k, p in enumerate(B_FRAC):
        if p:
            hbar(b, g, k - 0.36, k + 0.36, float(p), color="muted", k=0.6)
    for k in range(8):
        b.point(g(k, poisson(k, B_MEAN)), r=1.6, color="accent")
    b.caption = "blocks of 100"
    h = ph.Frame(c, (4, 36), (0, 0.2), box=(0, 0, 1.8, 1.7))
    h.axes("k", "", "", "", xticks=(5, 10, 15, 20, 25, 30, 35), xticklabels=("", "10", "", "20", "", "30", ""),
           yticks=(0, 0.1, 0.2), grid=False, over=0.1)
    for k, p in enumerate(J_FRAC):
        if p:
            hbar(c, h, k - 0.4, k + 0.4, float(p), color="muted", k=0.6)
    for k in range(5, 36):
        c.point(h(k, poisson(k, J_MEAN)), r=1.2, color="accent")
    c.caption = "clicks on the jar"
