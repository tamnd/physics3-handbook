"""A1, Chapter 13, fig:exo-exr-rv (exr:exo-read-curve). The radial velocity of a star of 0.95 solar masses, with
the velocity of its barycentre taken away, on 30 nights over 40 days. Simulated data.

The model: K = 38 m/s, P = 12.6 days, t0 = 2.0 days (the star crosses 0 on its way out), the answer of the
exercise. Thirty nights are drawn at random without repeats from the 41 nights 0 to 40, each observed at a random
time of up to 0.3 day after the start of the night, and each velocity gets a Gaussian error of 3 m/s, from a fixed
seed so that the figure does not change. The curve is the model.

Numbers checked below: 30 points within days 0 to 40.3; their scatter about the model is 2 to 4 m/s; the minimum
mass from the model is 0.42 Jupiter masses (the answer).
"""

import math

import numpy as np
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

K, P, T0, SIG = 38.0, 12.6, 2.0, 3.0
RNG = np.random.default_rng(1313)
NIGHTS = np.sort(RNG.choice(41, size=30, replace=False)) + RNG.uniform(0, 0.3, 30)
V = K * np.sin(2 * math.pi * (NIGHTS - T0) / P) + RNG.normal(0, SIG, 30)
RES = V - K * np.sin(2 * math.pi * (NIGHTS - T0) / P)
assert len(NIGHTS) == 30 and NIGHTS.max() < 40.3 and 2 < float(np.std(RES)) < 4
MSINI = K * (P * s.DAY / (2 * math.pi * s.G)) ** (1 / 3) * (0.95 * s.M_SUN) ** (2 / 3) / s.M_JUP
assert abs(MSINI - 0.42) < 0.005, MSINI

ALT = ("A graph of the radial velocity of a star, from minus 50 to 50 metres per second, against time, from 0 to "
       "40 days. Thirty dots with short error bars follow a sine that swings between plus and minus 38 metres per "
       "second and repeats every 12.6 days, with about three full swings in the 40 days.")


@figure("a1-13-exr-rv", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def exr_rv(c):
    f = ph.Frame(c, (0.0, 41.0), (-50.0, 50.0), box=(0, 0, 6.0, 3.0))
    f.axes("t", r"v_\mathrm{r}", "d", r"m/s", xticks=[0, 10, 20, 30, 40], yticks=[-40, -20, 0, 20, 40],
           grid=True)
    f.curve(lambda t: K * math.sin(2 * math.pi * (t - T0) / P), 0, 41, color="accent", width=style.CTRL, n=400)
    f.errorbars(NIGHTS, V, SIG, color="ink", r=1.4, cap=2.0)
