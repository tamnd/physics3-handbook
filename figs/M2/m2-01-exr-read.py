"""M2, Chapter 1, fig:sho-exr-read, for exr:sho-read-graph. A graph of x(t) to read the three numbers from.

x = A cos(omega0 t - phi) with A = 4.0 cm, T = 0.80 s and phi = pi/2, so the first crest is at t = T/4 = 0.20 s
(assert). The grid has a line every 0.1 s and every 1 cm, so the reader can read A, T and the time of the first crest.
"""

import math

from _m2_01 import X

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

A, T, PHI = 4.0, 0.80, math.pi / 2
W0 = 2 * math.pi / T
assert abs(PHI / W0 - 0.20) < 1e-12

ALT = ("A graph of the position x in centimetres against the time t in seconds, from 0 to 2 seconds, with a fine "
       "grid. A cosine curve starts at zero and rises, reaches its first crest at 4 centimetres at 0.2 seconds, and "
       "repeats every 0.8 seconds between plus and minus 4 centimetres.")


def x(t):
    return A * math.cos(W0 * t - PHI)


@figure("m2-01-exr-read", size=(FULL, 2.2), alt=ALT)
def read(c):
    f = ph.Frame(c, (0, 2.0), (-5, 5), box=(0, 0, 5.6, 2.6))
    xt = [k / 10 for k in range(21)]
    f.axes("t", "x", "s", "cm", xticks=xt, xticklabels=[f"{t:g}" if k % 4 == 0 else "" for k, t in enumerate(xt)],
           yticks=list(range(-5, 6)), yticklabels=[f"{y}" if y % 2 == 0 else "" for y in range(-5, 6)])
    f.curve(x, 0, 2.0, color=X)
