"""E1, Chapter 11, fig:lac-lab-ratio. The simulated run of lab:lac-nail-transformer (not a measurement): V2/V1 against
N2/N1 for the taps of 50, 100 and 200 turns and the whole secondary of 400 turns, over the primary of 200 turns. The
error bars come from the reading error of 0.3 mV of each voltage. The solid line is the least squares line through
the origin, slope 0.896; the dashed line is the ideal transformer, slope 1. The data come from _e1_11_lab."""

import math

import numpy as np
from _e1_11_lab import SLOPE, V1, V2, X, Y

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

YERR = Y * np.sqrt((0.3e-3 / V2) ** 2 + (0.3e-3 / V1) ** 2)
assert round(SLOPE, 3) == 0.896 and all(YERR < 0.02)

ALT = ("A graph of the ratio of the secondary voltage to the primary voltage against the turns ratio, from 0 to 2.2 "
       "on both axes. Four points at turns ratios 0.25, 0.5, 1 and 2, with small error bars, lie on a straight solid "
       "line through the origin of slope 0.896. A dashed line of slope 1, the ideal transformer, lies a little above "
       "them.")


@figure("e1-11-lab-ratio", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def lab_ratio(c):
    f = ph.Frame(c, (0, 2.2), (0, 2.2), box=(0, 0, 3.0, 2.1))
    f.axes(r"N_2/N_1", r"V_2/V_1", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1, 1.5, 2])
    f.curve(lambda x: x, 0, 2.15, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda x: SLOPE * x, 0, 2.15, color="accent")
    f.errorbars(X, Y, yerr=YERR, color="ink", r=2.0)
    c.text(f(2.0, 2.0), "slope 1", pos="above left")
    c.text(f(2.1, SLOPE * 2.1), "slope 0.896", pos="below right", color="accent")
