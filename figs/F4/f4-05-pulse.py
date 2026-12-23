"""F4, Chapter 5, fig:lpl-pulse. A pulse on an RC circuit as the difference of two shifted step responses.

ex:lpl-rc-pulse: tau = RC = 1.0 ms, a pulse of V0 = 5.0 V from d = 1.0 ms for T = 1.0 ms. (a) The input pulse (ink)
over 0 to 6 ms. (b) The step response 5(1 - e^(-(t - d)/tau)) switched on at d (dashed), minus the step response
switched on at d + T (dashed, negative), and their difference v_C (accent): its peak 5(1 - 1/e) = 3.1606 V at 2 ms and
1.1627 V at 3 ms (asserted, with python3 as in the text).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TAU, V0, D, TP = 1.0, 5.0, 1.0, 1.0
T = np.linspace(0, 6, 601)


def charge(t):
    return np.where(t > 0, V0 * (1 - np.exp(-np.clip(t, 0, None) / TAU)), 0.0)


UP = charge(T - D)
DOWN = -charge(T - D - TP)
V = UP + DOWN
VPK = V0 * (1 - math.exp(-1))
V3 = VPK * math.exp(-1)
assert round(VPK, 4) == 3.1606 and round(V3, 4) == 1.1627
assert abs(float(V.max()) - VPK) < 1e-9 and abs(V[np.searchsorted(T, 3.0)] - V3) < 1e-9

ALT = ("(a) A graph of the input voltage against time from 0 to 6 milliseconds: a square pulse of 5 volts from 1 to "
       "2 milliseconds. (b) Two dashed curves: a charging curve that starts at 1 millisecond and rises towards 5 "
       "volts, and its mirror image below zero that starts at 2 milliseconds and falls towards minus 5 volts. Their "
       "sum, a coloured curve, rises to a peak of 3.16 volts at 2 milliseconds and then decays, through 1.16 volts "
       "at 3 milliseconds.")


@figure("f4-05-pulse", size=(FULL, 2.0), panels=2, ratios=(0.85, 1.4), share=False, alt=ALT)
def pulse(a, b):
    f = ph.Frame(a, (0, 6), (0, 6.5), box=(0, 0, 1.55, 1.55))
    f.axes("t", "x", "ms", "V", xticks=[0, 2, 4, 6], yticks=[0, 5], grid=False)
    f.curve(([0, D, D, D + TP, D + TP, 6], [0, 0, V0, V0, 0, 0]), color="ink", width=style.CURVE)
    a.caption = "the input pulse"

    g = ph.Frame(b, (0, 6), (-5.5, 5.5), box=(0, 0, 2.6, 1.55))
    g.axes("t", "v", "ms", "V", xticks=[0, 2, 4, 6], yticks=[-5, 0, 5], grid=False, xat=-5.5)
    b.path([g(0, 0), g(6, 0)], color="light", width=style.GRID)
    g.curve((T, UP), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((T, DOWN), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((T, V), color="accent", width=style.CURVE)
    g.point(D + TP, VPK, r=1.8)
    g.point(D + TP + 1, V3, r=1.8)
    b.label(g(D + TP, VPK), "3.16\\,\\mathrm{V}", pos="above left", size="small", gap=3)
    b.label(g(D + TP + 1, V3), "1.16\\,\\mathrm{V}", pos="above right", size="small", gap=3)
    b.text(g(4.2, 3.6), "step at $d$", size="small", pos="right")
    b.text(g(4.2, -3.6), "step at $d + T$", size="small", pos="right")
    b.caption = "two shifted steps and $v_C$"
