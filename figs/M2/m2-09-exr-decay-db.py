"""M2, Chapter 9, fig:fou-exr-decay-db. The level of a guitar note at 196 Hz in dB against time, for
exr:fou-decay-db: the amplitude falls as e^{-t/(2 tau)} with 2 tau = 0.4343 s, 20 dB each second. The dots are the
level every 0.1 s with a scatter of up to 1.5 dB; the line is the model. Two points on the line are marked."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Dots of the level of a note from 0 to 3 seconds, falling along a straight line from 0 decibels at the start "
       "to minus 60 decibels at 3 seconds, with a little scatter. Two marked points on the line are at 0.5 seconds "
       "and minus 10 decibels, and at 2.5 seconds and minus 50 decibels.")

TWO_TAU = 20 * math.log10(math.e) / 20  # 20 dB per second: 2 tau = (8.686 dB)/(20 dB/s)


@figure("m2-09-exr-decay-db", size=(FULL, 2.4), alt=ALT)
def exr_decay_db(c):
    assert abs(TWO_TAU - 0.4343) < 1e-4
    fr = ph.Frame(c, (0, 3.2), (-70, 5), box=(0, 0, 8.0, 3.0))
    fr.axes("t", "\\text{level}", "s", "dB", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[-60, -40, -20, 0],
            grid=True)
    fr.curve(lambda t: -20 * t, 0, 3.2, color="ink", width=style.CONSTR)
    rng = np.random.default_rng(9)
    for t in np.arange(0.0, 3.01, 0.1):
        fr.point(t, -20 * t + rng.uniform(-1.5, 1.5), color="accent", r=1.3)
    for t in (0.5, 2.5):
        fr.point(t, -20 * t, color="ink", hollow=True, r=2.2)
        c.label(fr(t + 0.04, -20 * t + 5), f"({t},\\,{-20 * t:.0f}\\ \\mathrm{{dB}})", pos="right", gap=3)
