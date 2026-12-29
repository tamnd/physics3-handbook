"""F7, Chapter 2, fig:exr-nas-inequality, exr:nas-inequality. True minus mean longitude for the twelve oppositions of
Mars of Kepler's table (Frisch, Opera omnia III, 1860, p. 241), against the mean longitude. The accent curve is the
least-squares sine a sin L + b cos L of figs/F7/_f7_02.py, amplitude 10.40 degrees, rising through zero near 329
degrees."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import DIFF, INEQ_A, INEQ_AMP, INEQ_B, INEQ_PERI, MEAN  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert round(INEQ_AMP, 2) == 10.40 and round(INEQ_PERI) == 329
assert -10 < min(DIFF) and max(DIFF) < 10.7


def sine(L):
    return INEQ_A * math.sin(math.radians(L)) + INEQ_B * math.cos(math.radians(L))


XT = [0, 90, 180, 270, 360]
ALT = ("A graph of true minus mean longitude in degrees, from minus 12 to plus 12, against the mean longitude from 0 "
       "to 360 degrees. Twelve hollow marks lie between minus 10 and plus 10.7 degrees. An accent sine curve of "
       "amplitude about 10.4 degrees passes near them. It crosses zero going up near 329 degrees and going down near "
       "149 degrees.")


@figure("f7-02-exr-inequality", size=(4.25, 2.5), aspect="auto", alt=ALT)
def exr_inequality(c):
    ph.plot_frame(c, 0, 360, -12, 12, x=r"\text{mean longitude}", y=r"\text{true} - \text{mean}",
                  xunit=r"^\circ", yunit=r"^\circ",
                  xticks=XT, xticklabels=[str(v) for v in XT],
                  yticks=[-12, -6, 0, 6, 12], yticklabels=["-12", "-6", "0", "6", "12"], grid=False)
    c.segment((0, 0), (360, 0), color="muted", width=0.4)
    c.curve([(k, sine(k)) for k in range(361)], color="accent", width=1.1)
    for L, d in zip(MEAN, DIFF):
        c.point((L, d), hollow=True, r=2.4)
