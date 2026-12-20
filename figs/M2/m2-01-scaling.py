"""M2, Chapter 1, fig:sho-scaling. Two motions of one oscillator, let go from rest at x = A and at x = 2A.

x = A cos(2 pi t/T) and x = 2A cos(2 pi t/T), with t in units of the period T. The dots mark the zeros, at the
same times for both.
"""

import math

from _m2_01 import DASH

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the position against time from 0 to 2 periods, with the ticks minus 2A, minus A, A and 2A on the "
       "position axis. Two cosines start at their tops, one at A and one at 2A. The tall one is the short one "
       "stretched up and down. Both cross zero at a quarter, three quarters, one and a quarter and one and three "
       "quarters of a period, marked with dots.")


@figure("m2-01-scaling", size=(FULL, 2.2), alt=ALT)
def scaling(c):
    f = ph.Frame(c, (0, 2), (-2.3, 2.3), box=(0, 0, 6.6, 3.0))
    f.axes("t", "x", xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["0", "T/2", "T", "3T/2", "2T"],
           yticks=[-2, -1, 0, 1, 2], yticklabels=["-2A", "-A", "0", "A", "2A"], xat=0)
    f.curve(lambda t: math.cos(2 * math.pi * t), 0, 2, color="series1")
    f.curve(lambda t: 2 * math.cos(2 * math.pi * t), 0, 2, color="series2", dash=DASH["series2"])
    for t in (0.25, 0.75, 1.25, 1.75):
        f.point(t, 0, r=1.8)
