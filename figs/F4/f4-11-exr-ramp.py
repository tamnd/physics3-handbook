"""F4, Chapter 11, fig:grn-exr-ramp. The corner with no damper, loaded steadily over a whole period.

f0 = 1.2 Hz, T0 = 0.83 s, F0/k = 3.70 cm. During the ramp x = (F0/k)(t/T0 - sin(w0 t)/(w0 T0)), after it F0/k: the
corner meets the end sag at t = T0 with zero velocity (asserted) and stays there. The load drawn in the same units,
(F0/k) min(t/T0, 1), dashed.
"""

import math

import numpy as np

from _f4_11 import CK, F0, T0, W0

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

END = 100 * F0 / CK
TS = np.linspace(0, 2.0, 801)
X = np.where(TS < T0, END * (TS / T0 - np.sin(W0 * TS) / (W0 * T0)), END)
LOAD = END * np.minimum(TS / T0, 1)
assert round(END, 2) == 3.70 and abs(1 - math.cos(W0 * T0)) < 1e-12

ALT = ("The load and the sinking of a corner with no damper, against time from 0 to 2 seconds. The load, dashed, "
       "rises in a straight line to its end value at 0.83 seconds and stays. The corner, highlighted, lags below "
       "the line with a wobble, catches up with it exactly at 0.83 seconds at 3.70 centimetres, and stays there "
       "without ringing.")


@figure("f4-11-exr-ramp", size=(WIDE, 1.6), alt=ALT)
def ramp(c):
    f = ph.Frame(c, (0, 2.0), (0, 4.4), box=(0, 0, 3.4, 1.5))
    f.axes("t", "x", "s", "cm", xticks=[0, T0, 2], xticklabels=["0", "0.83", "2"], yticks=[0, 2, END],
           yticklabels=["0", "2", "3.70"], grid=False)
    f.curve((TS, LOAD), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((TS, X), color="accent")
    f.point(T0, END, color="accent", r=1.8)
