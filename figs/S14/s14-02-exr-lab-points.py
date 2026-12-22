"""S14, Chapter 2, fig:vel-exr-lab-points. A second run of the toy car lab, slower (SIMULATED readings).

RUN2_T, RUN2_X in _s14_02b.py: simulated from a true velocity of 0.25 m/s and 0.100 m at t = 0, with a scatter of
0.005 m; error bars of 0.01 m. The figure leaves out the line, because exr:vel-lab-fit asks the reader to draw it.
"""

from _s14_02b import RUN2_T, RUN2_X

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of position x from 0 to 0.8 metres against time t from 0 to 2.6 seconds, with a light grid. Seven "
       "points with short error bars, one each 0.4 s from 0 to 2.4 s, rise from 0.10 m to 0.70 m.")


@figure("s14-02-exr-lab-points", size=(4.6, 2.4), aspect="auto", alt=ALT)
def points(c):
    f = ph.Frame(c, (0, 2.6), (0, 0.8))
    f.axes("t", "x", "s", "m", xticks=[0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4],
           yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8],
           xticklabels=["0", "0.4", "0.8", "1.2", "1.6", "2.0", "2.4"],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7", "0.8"], over=(0.12, 0.04))
    f.errorbars(RUN2_T, RUN2_X, yerr=0.01, r=1.8, color="accent")
