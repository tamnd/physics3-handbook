"""B1, Chapter 4, fig:bdy-lab-ppg, Section 6 (the step lab). A SIMULATED light signal of a fingertip on the camera
and flash of a phone, 6 s at rest. Model: the brightness is 1 minus a dip after each beat, dip(tau) = 0.3 (tau/0.12)
exp(1 - tau/0.12) for tau > 0 (deepest 0.12 s after the beat), plus a slow drift and a small noise (fixed seed).
Beats every 60/68 s from 0.30 s: seven beats, six intervals in 5.29 s, so 6 x 60/5.29 = 68 per minute. The dots
mark the darkest point of each beat."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

T = 60 / 68
BEATS = [0.30 + k * T for k in range(7)]
assert BEATS[-1] < 6 and round(BEATS[-1] - BEATS[0], 2) == 5.29 and round(6 * 60 / 5.29) == 68
RNG = np.random.default_rng(4)


def dip(tau):
    return 0.3 * (tau / 0.12) * math.exp(1 - tau / 0.12) if tau > 0 else 0.0


def light(t):
    return 1 - sum(dip(t - b) for b in BEATS + [BEATS[0] - T]) + 0.02 * math.sin(2 * math.pi * t / 5.0)


TS = np.linspace(0, 6, 601)
YS = [light(t) + 0.006 * RNG.standard_normal() for t in TS]

ALT = ("A graph of the brightness of the light through a fingertip, relative, from 0.6 to 1.1, against the time in "
       "seconds, from 0 to 6. The trace stays near 1 and dips sharply seven times, at even intervals, each time "
       "recovering more slowly. Dots mark the bottom of each dip. The trace is simulated.")


@figure("b1-04-lab-ppg", size=(4.8, 2.2), aspect="auto", alt=ALT)
def lab_ppg(c):
    ph.plot_frame(c, 0, 6.2, 0.6, 1.1, x="t", xunit="s", y=r"\text{brightness}", xticks=[0, 1, 2, 3, 4, 5, 6],
                  yticks=[0.6, 0.8, 1.0])
    c.curve(list(zip(TS, YS)), color="accent")
    for b in BEATS:
        c.point((b + 0.12, light(b + 0.12)), color="accent", r=2.0)
    c.text((3.1, 1.06), "simulated", pos="center")
