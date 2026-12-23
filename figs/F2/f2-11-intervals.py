"""F2, Chapter 11, fig:mcp-intervals. The intensity ratio from a level and its three 95 percent intervals
(sec:mcp-coverage).

The histogram of the 10^5 simulated ratios Y = 10^(Delta L / 10), Delta L normal about 0 dB with u = SI_UL, drawn as
a density in cells 0.1 wide from 0 to 6, and three bars under it: the law's interval 1 -+ 1.96 u(y) with u(y) =
(ln 10 / 10) SI_UL, the probabilistically symmetric interval and the shortest interval of the simulation. The asserts
check the numbers of the caption.
"""

import math

from _f2_11 import K95, SI_M, SI_UL, hist, ibar, intensity, intensity_z, steps

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

Y = 10 ** (SI_UL * intensity_z() / 10)
S = intensity()
U = math.log(10) / 10 * SI_UL
LAW = (1 - K95 * U, 1 + K95 * U)
DENS = hist(Y, 0, 6, 60)
TOP = 0.9
assert SI_M == 10 ** 5 and S["M"] == SI_M and SI_UL == 3.0
assert (f"{LAW[0]:.3f}", f"{LAW[1]:.3f}") == ("-0.354", "2.354")
assert (f"{S['sym'][0]:.3f}", f"{S['sym'][1]:.3f}") == ("0.256", "3.847")
assert (f"{S['short'][0]:.3f}", f"{S['short'][1]:.3f}") == ("0.116", "3.113")
assert DENS.index(max(DENS)) == 6 and max(DENS) < 0.9 * TOP
assert (Y >= 6).sum() < 0.006 * SI_M and Y.min() > 0 and DENS[-1] > 0

ALT = ("A histogram of the ratio Y, from 0 to 6, drawn as a density from 0 to 0.9. The bars rise steeply from 0 to a "
       "peak of about 0.74 near 0.65 and fall in a long tail to the right that is still above zero at 6. Under the "
       "plot, three horizontal bars: law, from -0.354 to 2.354, reaching left of zero; symmetric, from 0.256 to 3.847;"
       " and shortest, from 0.116 to 3.113.")


@figure("f2-11-intervals", size=(FULL, 2.7), alt=ALT)
def intervals(c):
    f = ph.Frame(c, (-0.5, 6.0), (0, TOP), box=(0, 0, 4.0, 1.8))
    f.axes("Y", "p(Y)", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 0.3, 0.6, 0.9), grid=False, over=0.1,
           yat=0)
    steps(c, f, DENS, 0, 0.1)
    ibar(c, f, *LAW, 0, r"\text{law}")
    ibar(c, f, *S["sym"], 1, r"\text{symmetric}")
    ibar(c, f, *S["short"], 2, r"\text{shortest}")
