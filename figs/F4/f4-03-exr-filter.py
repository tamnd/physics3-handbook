"""F4, Chapter 3, fig:ftr-exr-filter. The factor of a mean over one period of the mains.

|g~| = |sinc(pi nu tau)| for tau = 20 ms (ink), against nu from 0 to 200 Hz, with a grid every 10 Hz and every 0.1.
It is zero at 50, 100, 150 and 200 Hz, and 0.983632, 0.935489 and 0.636620 at 5, 10 and 25 Hz (asserted).
"""

import math

import numpy as np
from _f4_03 import sinc

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAU = 0.020
NU = np.linspace(0, 200, 2001)
G = np.abs(sinc(math.pi * NU * TAU))
VAL = [float(sinc(np.array([math.pi * n * TAU]))[0]) for n in (5, 10, 25)]
assert [round(v, 6) for v in VAL] == [0.983632, 0.935489, 0.636620]
assert all(abs(math.sin(math.pi * n * TAU)) < 1e-12 for n in (50, 100, 150, 200))

ALT = ("A graph of the size of the factor against the frequency from 0 to 200 hertz, on a fine grid. It starts at 1, "
       "falls to zero at 50 hertz, and then makes smaller and smaller humps that touch zero at 100, 150 and 200 "
       "hertz.")


@figure("f4-03-exr-filter", size=(WIDE, 1.9), alt=ALT)
def exr_filter(c):
    f = ph.Frame(c, (0, 200), (0, 1.0), box=(0, 0, 3.6, 1.9))
    xt = list(range(0, 201, 10))
    yt = [round(0.1 * k, 1) for k in range(11)]
    f.axes("\\nu", "|\\tilde{g}|", "Hz", "", xticks=xt, yticks=yt,
           xticklabels=[str(x) if x % 50 == 0 else "" for x in xt],
           yticklabels=[("%g" % y) if y in (0.0, 0.5, 1.0) else "" for y in yt], grid=True)
    f.curve((NU, G), color="ink", width=style.CURVE)
