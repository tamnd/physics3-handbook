"""M2, Chapter 3, fig:rsn-lab-sweep. The stepped sweep of the glass lab: simulated readings, not a measurement.

The square of each of the 41 amplitude readings of data/M2/rsn-glass-resonance/extract/sweep.csv, from 808.0 to
812.0 Hz in steps of 0.1 Hz, and the Lorentzian on a floor that fits them best (_m2_03b): peak P0 = 1.061, centre
810.001 Hz, full width at half power 0.895 Hz, floor 0.0010. The dashed line is half the peak above the floor; it
meets the curve at 809.553 and 810.448 Hz. Q = 810.0/0.895 = 905.
"""

import numpy as np
from _m2_03b import A_SW, DF, F_HZ, FC, P_SW, lorentz_floor

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HALF = P_SW[0] / 2 + P_SW[3]
assert abs(FC - DF / 2 - 809.553) < 0.002 and abs(FC + DF / 2 - 810.448) < 0.002

ALT = ("Simulated readings. A graph of the square of the amplitude, from 0 to 1.2, against the frequency of the "
       "tone, from 808 to 812 hertz. Forty-one dots rise from about 0.05 at both ends to a sharp peak of about "
       "1.05 at 810 hertz, and a smooth curve passes through them. A dashed line at half the height meets the "
       "curve at 809.55 and 810.45 hertz, and a double arrow between these points is marked with the width 0.895 "
       "hertz.")


@figure("m2-03-lab-sweep", size=(FULL, 2.6), alt=ALT)
def lab_sweep(c):
    f = ph.Frame(c, (808, 812), (0, 1.2), box=(0, 0, 8.4, 3.2))
    f.axes(r"f", r"a^2", xunit="Hz", xticks=[808, 809, 810, 811, 812], yticks=[0, 0.5, 1.0], over=0.2)
    xs = np.linspace(808, 812, 801)
    f.curve((xs, lorentz_floor(P_SW, xs)), color="series1")
    for x, a in zip(F_HZ, A_SW, strict=True):
        f.point(x, a * a, color="ink", r=1.6)
    c.segment(f(808, HALF), f(812, HALF), color="muted", width=style.CTRL, dash="dashed")
    c.arrow(f(FC - DF / 2, HALF - 0.08), f(FC + DF / 2, HALF - 0.08), color="ink", width=style.CTRL, both=True)
    c.label(f(FC, HALF - 0.08), r"\Delta f = 0.895\ \mathrm{Hz}", pos="below")
