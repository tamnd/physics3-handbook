"""M2, Chapter 5, fig:chn-lab-track (sec:chn-beaded-string). The simulated track of bead 1 in the free swing of mode 3,
not a measurement, as Tracker gives it at 240 frames per second. The frequency is the one of the reading
(data/M2/chn-beaded-string/extract/modes.csv, t10 = 1.815 s, so f3 = 5.510 Hz) and the amplitude at the frame of the
largest swing is the 7.7 mm of shapes.csv. The swing decays as exp(-t/tau) with Q = 100, tau = Q/(pi f3) = 5.8 s:
y = 7.7 mm exp(-(t - t1)/tau) cos(2 pi f3 (t - t1)), with the first marked maximum at t1 = 0.100 s and the second
10 swings later, at t1 + t10 = 1.915 s. The dots are the frames, from 0 to 2.2 s."""

import math

import numpy as np

from _m2_05_lab import SHAPES, T10
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of simulated position, not a measurement: the displacement y 1 of bead 1 in millimetres, from minus "
       "10 to 10, against the time in seconds, from 0 to 2.2. A row of close dots forms a sine wave with about 12 "
       "swings, whose height shrinks slowly from about 7.8 to about 5.4 millimetres. Two dashed vertical lines mark two "
       "maxima, at 0.10 and 1.92 seconds, ten swings apart, and a double arrow between them is marked t 10 equals "
       "1.815 seconds.")

T = float(T10[2])
F3 = 10 / T
Y0 = float(SHAPES["y1_mm"][2])
TAU = 100 / (math.pi * F3)
T1 = 0.100


def y(t):
    return Y0 * np.exp(-(t - T1) / TAU) * np.cos(2 * math.pi * F3 * (t - T1))


@figure("m2-05-lab-track", size=(FULL, 2.3), alt=ALT)
def lab_track(c):
    f = ph.Frame(c, (0, 2.2), (-10, 10), box=(0, 0, 4.6, 1.9))
    f.axes("t", "y_1", "s", "mm", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[-8, -4, 0, 4, 8], grid=False)
    c.path([f(0, 0), f(2.2, 0)], color="muted", width=style.CONSTR, dash="dotted")
    ts = np.arange(0, 2.2, 1 / 240)
    f.curve((ts, y(ts)), color="muted", width=style.CONSTR)
    for t in ts:
        f.point(t, y(t), r=0.55)
    for t in (T1, T1 + T):
        c.path([f(t, -10), f(t, 10)], color="accent", width=style.CTRL, dash="dashed")
    c.arrow(f(T1, 9.0), f(T1 + T, 9.0), both=True, color="accent", width=style.CTRL)
    c.label(f(T1 + T / 2, 9.0), r"t_{10} = 1.815\ \mathrm{s}", pos="above", color="accent")
