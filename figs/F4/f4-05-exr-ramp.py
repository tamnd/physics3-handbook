"""F4, Chapter 5, fig:lpl-exr-ramp. A ramp on the RC circuit.

tau = RC = 1.0 ms and the input x = t in V with t in ms (1 V/ms). The capacitor follows v = t - 1 + e^(-t) (accent):
flat at the start, then 1 V below the ramp, which is a lag of tau in time (dashed, from t = 4 to 5 ms at v = 4 V). At
t = 5 ms, v = 4 + e^(-5) = 4.0067 V (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 6, 601)
V = T - 1 + np.exp(-T)
assert round(5 - 1 + math.exp(-5), 4) == 4.0067

ALT = ("A graph of voltage against time from 0 to 6 milliseconds. A straight line rises at 1 volt per millisecond. "
       "A coloured curve starts flat at 0 and then runs parallel to the line, 1 volt below it. A short dashed "
       "horizontal segment at 4 volts joins the line at 4 milliseconds to the curve near 5 milliseconds, marked "
       "tau.")


@figure("f4-05-exr-ramp", size=(WIDE, 1.8), alt=ALT)
def exr_ramp(c):
    f = ph.Frame(c, (0, 6), (0, 6.5), box=(0, 0, 3.2, 1.55))
    f.axes("t", "v", "ms", "V", xticks=[0, 2, 4, 6], yticks=[0, 2, 4, 6], grid=False)
    f.curve(([0, 6], [0, 6]), color="ink", width=style.VECTOR)
    f.curve((T, V), color="accent", width=style.CURVE)
    c.path([f(4, 4), f(5, 4)], color="ink", width=style.CTRL, dash="dashed")
    c.label(f(4.75, 4), "\\tau", pos="above", size="small", gap=1)
    c.label(f(2.4, 2.4), "x", pos="above left", size="small")
    c.label(f(3.0, 3 - 1 + math.exp(-3)), "v_C", pos="below right", size="small", color="accent")
