"""E1, Chapter 8, fig:bsv-lab-balance. The simulated run of lab:bsv-coil-balance (_e1_08_lab: two coils of 50 turns,
R = 4.50 cm, d = 10 mm, eta = 0.949, one to four AA cells). Not a measurement. The force F = (m_r - m_a) g/2 against
I^2, with error bars from the reading of the scale (0.01 g in each of two readings, so 0.0069 mN on F), and the line
through the origin with the slope 13.47e-3 N/A^2 (assert in _e1_08_lab)."""

import math

import numpy as np
from _e1_08_lab import FB, G, IB, K_FIT

from _e1_02 import Frame
from phb.figlib import WIDE, figure, style

ERR = 0.01e-3 * G / math.sqrt(2)
assert abs(ERR * 1e3 - 0.0694) < 0.001

ALT = ("A graph of the force between the two coils, in millinewtons, against the square of the current, in amperes "
       "squared, from 0 to 0.5. Four points with short error bars lie on a straight line through the origin; the "
       "largest is about 6 millinewtons at 0.45 amperes squared.")


@figure("e1-08-lab-balance", size=(WIDE * 0.7, 2.1), alt=ALT)
def labbalance(c):
    f = Frame(c, (0, 0.5), (0, 7), (0, 0, 2.6, 1.8))
    f.axes(r"I^2\ (\mathrm{A}^2)", r"F\ (\mathrm{mN})", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 2, 4, 6))
    xs = np.array([0.0, 0.48])
    f.curve(xs, K_FIT * 1e3 * xs, color="accent", width=style.CTRL)
    for i, F in zip(IB, FB):
        x, y = float(i) ** 2, float(F) * 1e3
        c.segment(f(x, y - ERR * 1e3), f(x, y + ERR * 1e3), color="ink", width=style.CTRL)
        f.mark(x, y, color="ink")
    c.label(f(0.3, K_FIT * 1e3 * 0.3), r"k = 13.47\ \mathrm{mN/A^2}", pos="below right", color="accent",
            gap=5)
