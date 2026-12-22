"""T1, Chapter 1, fig:tem-exr-leak. The pressure of a jar with a poor seal, kept at 20.0 °C for a day.

For exr:tem-lab-leak. Simulated readings every 2 h for 24 h: the line 86.30 + 0.050 t kPa (t in hours) with a scatter
of 0.01 to 0.02 kPa, starting at 86.30 and ending at 87.50 kPa; error bars of 0.02 kPa; no line. Asserted: the
least-squares slope is 0.050 kPa/h.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

H = [2.0 * k for k in range(13)]
DEV = [0.0, 0.01, -0.01, 0.02, -0.01, 0.0, 0.01, -0.02, 0.01, 0.0, -0.01, 0.01, 0.0]
P = [round(86.30 + 0.050 * h + d, 2) for h, d in zip(H, DEV)]
assert P[0] == 86.30 and P[-1] == 87.50
assert round(ph.linear_fit(H, P).slope, 3) == 0.050

ALT = ("Simulated readings. A graph of the pressure of a jar in kilopascals, from 86.2 to 87.6, against the time in "
       "hours, from 0 to 24. Thirteen points, one every 2 hours with error bars of 0.02, rise steadily on a straight "
       "line from 86.30 to 87.50.")


@figure("t1-01-exr-leak", size=(WIDE, 2.4), alt=ALT)
def exr_leak(c):
    f = ph.Frame(c, (0, 26), (86.2, 87.6), box=(0, 0, 3.2, 2.0))
    f.axes("t", "p", "h", "kPa", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[86.2, 86.6, 87.0, 87.4],
           yticklabels=["86.2", "86.6", "87.0", "87.4"], over=0.15)
    f.errorbars(H, P, yerr=0.02, color="accent")
