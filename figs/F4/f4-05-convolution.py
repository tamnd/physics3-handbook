"""F4, Chapter 5, fig:lpl-convolution. The response of an RC circuit to a pulse as a sum of delayed kicks.

tau = 1.0 ms. (a) A pulse of 5.0 V from 1 to 2 ms (ink), cut into five slices of 0.2 ms. (b) Each slice is a kick
of 5 V x 0.2 ms = 1 V ms at its centre u_k = 1.1, 1.3, 1.5, 1.7 and 1.9 ms, answered by (1 V ms / tau) e^(-(t - u_k)/tau),
which starts at 1 V (thin). Their sum (dashed) follows the exact response of eq:lpl-rc-pulse (accent), whose peak is
5(1 - 1/e) = 3.1606 V at 2 ms; at 3 ms the sum is within 0.6 % of the exact 1.1627 V (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TAU, V0, D, TP = 1.0, 5.0, 1.0, 1.0
T = np.linspace(0, 6, 481)
U = D + 0.1 + 0.2 * np.arange(5)
KICKS = [np.where(T >= u, V0 * 0.2 / TAU * np.exp(-(T - u) / TAU), 0.0) for u in U]
SUM = sum(KICKS)


def charge(t):
    return np.where(t > 0, V0 * (1 - np.exp(-np.clip(t, 0, None) / TAU)), 0.0)


EXACT = charge(T - D) - charge(T - D - TP)
assert round(float(EXACT.max()), 4) == round(V0 * (1 - math.exp(-1)), 4) == 3.1606
i3 = np.searchsorted(T, 3.0)
assert abs(SUM[i3] / EXACT[i3] - 1) < 0.006 and round(float(EXACT[i3]), 4) == 1.1627

ALT = ("(a) A graph of a pulse of 5 volts from 1 to 2 milliseconds, cut by thin lines into five slices. (b) Five "
       "thin decaying curves, each starting at 1 volt at the centre of a slice, and their dashed sum, which rises "
       "in small steps to about 3.2 volts at 2 milliseconds and then decays. A smooth coloured curve, the exact "
       "response, runs through the steps.")


@figure("f4-05-convolution", size=(FULL, 1.8), panels=2, ratios=(0.85, 1.4), share=False, alt=ALT)
def convolution(a, b):
    f = ph.Frame(a, (0, 3), (0, 6.5), box=(0, 0, 1.5, 1.4))
    f.axes("t", "x", "ms", "V", xticks=[0, 1, 2, 3], yticks=[0, 5], grid=False)
    f.curve(([0, 1, 1, 2, 2, 3], [0, 0, 5, 5, 0, 0]), color="ink", width=style.CURVE)
    for u in (1.2, 1.4, 1.6, 1.8):
        a.path([f(u, 0), f(u, 5)], color="ink", width=style.CONSTR)
    a.caption = "five slices"

    g = ph.Frame(b, (0, 6), (0, 4), box=(0, 0, 2.6, 1.4))
    g.axes("t", "v_C", "ms", "V", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 1, 2, 3], grid=False)
    for k in KICKS:
        g.curve((T, k), color="ink", width=style.CONSTR)
    g.curve((T, SUM), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((T, EXACT), color="accent", width=style.CURVE)
    b.text(g(2.15, 3.3), "sum of kicks", size="small", pos="right")
    b.text(g(1.05, 1.5), "one kick", size="small", pos="left")
    b.caption = "the answers and their sum"
