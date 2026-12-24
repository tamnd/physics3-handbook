"""A1, Chapter 11, fig:hub-exr-phillips (exr:hub-phillips-use). The peak absolute magnitude in B against the decline
dm15 of the 11 normal type Ia supernovae of data/A1/csp-snia (Carnegie Supernova Project, krisciunas2017), with the
distance modulus from the redshift and H0 = 70 km/s/Mpc, as in fig:hub-snia-curves. The line is the fit of
eq:hub-phillips, M_B = -18.950 + 0.592 (dm15 - 1.1).

The program checks the fit, a = -18.950 and b = 0.592, and the range of dm15 from 0.83 to 1.39 mag.
"""

import math

import numpy as np

from phb.figlib import BACK, figure, style
from phb.figlib import physics as ph

from _a1_11 import C_KMS, csp

S = csp()
MU = [5 * math.log10(C_KMS * r["z"] / 70.0 * 1e5) for r in S]
M = np.array([r["bmax"] - mu for r, mu in zip(S, MU)])
DM = np.array([r["dm15_b"] for r in S])
B, A = np.polyfit(DM - 1.1, M, 1)
assert (round(A, 3), round(B, 3), round(DM.min(), 2), round(DM.max(), 2)) == (-18.95, 0.592, 0.83, 1.39)

ALT = ("A graph of the peak absolute magnitude in blue light, from minus 19.4 at the top to minus 18.4 at the "
       "bottom, against the decline in 15 days from 0.7 to 1.7 magnitudes, with a grid. Eleven dots between "
       "decline 0.83 and 1.39 scatter about a straight line that falls to the right, from minus 19.18 at 0.7 to "
       "minus 18.59 at 1.7: the supernovae that fade faster are fainter.")


@figure("a1-11-exr-phillips", size=(3.4, 2.6), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, (0.7, 1.7), (-18.4, -19.4), box=(0.0, 0.0, 2.9, 2.2))
    f.axes(r"\Delta m_{15}", r"M_B", "mag", "mag", xticks=[0.7, 0.9, 1.1, 1.3, 1.5, 1.7],
           yticks=[-18.4, -18.6, -18.8, -19.0, -19.2, -19.4], grid=True, over=(0.12, 0.1))
    c.path([f(0.7, A + B * (0.7 - 1.1)), f(1.7, A + B * (1.7 - 1.1))], color="ink", width=style.CURVE)
    for x, y in zip(DM, M):
        c.point(f(x, y), color="series1", r=1.9)
