"""M2, Chapter 12, fig:itf-incoherent. Two sources of the same frequency and amplitude whose phase difference jumps
at random (as two violins tuned alike, or two lamps). The geometry of the first worked example: d = 1.00 m, 680 Hz,
lambda = 0.5044 m, far away. For a fixed source phase difference phi_s the intensity is I/I1 = 2 + 2 cos(k d sin(theta)
+ phi_s). (a) Four patterns, each for one random phi_s: the loud and quiet angles move from one to the next. (b) The
mean of 20000 such patterns, with the seeded random phases spread evenly over a full turn: flat at I1 + I2 = 2 I1,
within the small scatter of a finite set of random numbers."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12d import D_EX, LAM_EX, far_intensity

ALT = ("Two graphs of the intensity over I1 against the angle theta from minus 90 to 90 degrees. Left: four thin "
       "curves, each between 0 and 4, with their peaks and zeros at different angles. Right: the mean of "
       "20000 such curves, a red line that stays close to a dashed line at 2 at every angle.")

RNG = np.random.default_rng(12)
PH4 = RNG.uniform(0, 2 * math.pi, 4)
PHN = RNG.uniform(0, 2 * math.pi, 20000)


@figure("m2-12-incoherent", size=(FULL, 2.2), panels=2, alt=ALT)
def incoherent(a, b):
    ths = np.linspace(-90, 90, 721)
    rad = np.radians(ths)
    fa = ph.Frame(a, (-90, 90), (0, 4.4), box=(0, 0, 3.0, 2.4))
    fa.axes("\\theta", "I/I_1", xticks=[-90, 0, 90], yticks=[0, 2, 4], grid=False,
            xticklabels=["-90^\\circ", "0", "90^\\circ"])
    for p in PH4:
        fa.curve((ths, far_intensity(rad, D_EX, LAM_EX, p)), color="ink", width=style.CTRL)
    a.caption = "four instants"
    fb = ph.Frame(b, (-90, 90), (0, 4.4), box=(0, 0, 3.0, 2.4))
    fb.axes("\\theta", "I/I_1", xticks=[-90, 0, 90], yticks=[0, 2, 4], grid=False,
            xticklabels=["-90^\\circ", "0", "90^\\circ"])
    mean = np.zeros_like(rad)
    for p in PHN:
        mean += far_intensity(rad, D_EX, LAM_EX, p)
    mean /= len(PHN)
    assert np.max(np.abs(mean - 2)) < 0.06
    fb.curve(([-90, 90], [2, 2]), color="muted", width=style.CTRL, dash="dashed")
    fb.curve((ths, mean))
    b.caption = "the mean of 20000"
