"""M2, Chapter 4, fig:cpl-exr-damped (exr:cpl-damped-beats). The record x1(t) of one of two equal coupled
pendulums in air, when only this pendulum starts, at 8 cm: x1 = 8 cm exp(-gamma t/2) cos(Delta t/2) cos(omega t),
the beats of eq:cpl-beats with both modes damped at the same rate. The beat period is 40 s (Delta = 2 pi/40 s), a
swing takes 1.50 s (omega = 2 pi/1.50 s), and gamma = 2 ln(1.25)/40 s = 0.01116 1/s, so the largest swing falls by
the factor 0.80 in each beat period: Q = omega/gamma = 375, and the coupling ratio is about 1.50/40 = 0.038."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the displacement x 1 in centimetres against time from 0 to 120 seconds, with a grid every 10 "
       "seconds and every centimetre. Fast swings start at 8 centimetres, shrink to zero near 20 seconds, grow to "
       "about 6.4 centimetres near 40 seconds, shrink to zero near 60 seconds, grow to about 5.1 centimetres near "
       "80 seconds, and shrink to zero near 100 seconds.")

TB, T0 = 40.0, 1.50
GAMMA = 2 * math.log(1.25) / TB


@figure("m2-04-exr-damped", size=(FULL, 2.6), alt=ALT)
def exr_damped(c):
    c.view(0, 10.6, 0, 5.2)
    f = ph.Frame(c, (0, 120), (-9, 9), box=(1.0, 0.4, 9.6, 4.8))
    f.axes("t", "x_1", "s", "cm", xticks=list(range(0, 121, 10)), yticks=list(range(-8, 9)), xat=-9,
           yticklabels=[str(v) if v % 2 == 0 else "" for v in range(-8, 9)])
    t = np.linspace(0, 120, 5000)
    x1 = 8.0 * np.exp(-GAMMA * t / 2) * np.cos(math.pi * t / TB) * np.cos(2 * math.pi * t / T0)
    c.path([f(0, 0), f(120, 0)], color="muted", width=0.4)
    f.curve((t, x1), color="ink", width=0.45)
