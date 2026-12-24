"""A1, Chapter 13, fig:exo-exr-transit (exr:exo-read-transit). Two transits of a planet across a star of 0.80 solar
radii and 0.85 solar masses, seen by a space telescope. Simulated data.

The model: depth 0.005 (k = 0.0707), P = 5.4 days, a central transit (b = 0) across a disk of uniform brightness
(transit_flux of _a1_13.py), with a from Kepler's third law, 0.0571 au, so a/R_star = 15.3. One point every 15
minutes over 8 days, each with a Gaussian scatter of 400 parts in a million, from a fixed seed. The middles are at
1.6 and 7.0 days.

Numbers checked below: a = 0.0571 au; the duration from the first to the fourth contact 2.85 to 2.95 hours (the
answer: 2.9 hours); the scatter of the points outside the transits 350 to 450 parts in a million.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

DEPTH, P, RS, MS, TM = 0.005, 5.4, 0.80, 0.85, 1.6
K = math.sqrt(DEPTH)
A = (MS * (P / 365.25) ** 2) ** (1 / 3)
assert abs(A - 0.0571) < 0.00005, A
AR = A * s.AU / (RS * s.R_SUN)
T14 = P * 24 / math.pi * math.asin((1 + K) / AR)
assert 2.85 < T14 < 2.95, T14
T = np.arange(0, 8, 15 / 1440)
PHI = 2 * math.pi * (((T - TM) / P + 0.5) % 1 - 0.5)
Z = np.where(np.cos(PHI) > 0, AR * np.abs(np.sin(PHI)), 99.0)
RNG = np.random.default_rng(1314)
F = s.transit_flux(Z, K) + RNG.normal(0, 400e-6, len(T))
OUT = Z > 1 + K
assert 350e-6 < float(np.std(F[OUT])) < 450e-6

ALT = ("A graph of the light of a star, divided by its level outside the transits, from 0.993 to 1.002, against "
       "time from 0 to 8 days. Dots scatter in a band about 0.001 wide around 1.000. Twice, near 1.6 and 7.0 days, "
       "a few dots drop together to near 0.995 for about 3 hours and then return.")


@figure("a1-13-exr-transit", size=(FULL, 2.3), aspect="auto", alt=ALT)
def exr_transit(c):
    f = ph.Frame(c, (0.0, 8.0), (0.993, 1.002), box=(0, 0, 10.0, 3.4))
    f.axes("t", "F", "d", "", xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8], yticks=[0.994, 0.996, 0.998, 1.0],
           yticklabels=["0.994", "0.996", "0.998", "1.000"], grid=True)
    for x, y in zip(T, F):
        f.point(x, y, color="ink", r=0.8)
