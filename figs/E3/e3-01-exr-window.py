"""E3, Chapter 1, fig:lit-exr-window (exr:lit-square-window). The mean of cos^2 over a window that is not a whole
number of periods.

m(T) = (1/2)(1 + sin(2 w T)/(2 w T)) with w T = 2 pi N for N periods, from N = 0.02 to 5, and the bounds
(1/2)(1 +- 1/(2 w T)) from N = 0.2, dashed. For red light (461 THz) and T = 1 ns the bound is 1.7e-7; 1 percent needs
w T = 50, or 8 periods (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NU = 461e12
assert round(1 / (2 * 2 * math.pi * NU * 1e-9) * 1e7, 1) == 1.7
assert round(50 / (2 * math.pi), 1) == 8.0

N = np.linspace(0.02, 5.0, 1200)
M = 0.5 * (1 + np.sin(4 * np.pi * N) / (4 * np.pi * N))
NB = np.linspace(0.2, 5.0, 300)

ALT = ("A graph of the mean of cos squared over the time from 0 to T against T in periods, from 0 to 5. The curve "
       "starts at 1, falls below one half before the first half period, and then swings above and below one half, "
       "the swings getting smaller. It crosses one half every quarter period. Two dashed curves above and below one "
       "half close in on it and bound the swings.")


@figure("e3-01-exr-window", size=(FULL * 0.8, 2.0), alt=ALT)
def window(c):
    f = ph.Frame(c, (0.0, 5.2), (0.3, 1.05), box=(0.0, 0.0, 7.0, 3.0))
    f.axes(r"T\nu", r"\overline{\cos^2}", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0.3, 0.5, 0.7, 0.9])
    for s in (1, -1):
        f.curve((NB, 0.5 * (1 + s / (4 * np.pi * NB))), color="muted", width=style.VECTOR, dash="dashed")
    f.curve((N, M))
