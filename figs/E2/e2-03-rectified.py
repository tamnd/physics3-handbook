"""E2, Chapter 3, fig:dio-rectified. The output of a bridge rectifier with no capacitor.

(a) The source v = V_p sin(wt), V_p = 12.7 V at 50 Hz, over 40 ms. (b) The load voltage |v| - 2 V_F with V_F = 1.0 V
while |v| > 2 V_F, zero near each crossing: a bump every 10 ms with the peak 10.7 V.
"""

import math

from _e2_03 import F_MAINS, V_F, V_P

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(V_P - 2 * V_F - 10.73) < 0.01

ALT = ("Two graphs of voltage against time over 40 milliseconds. The first is the source, a sine between plus and "
       "minus 12.7 volts. The second is the load voltage: a row of eight bumps, all above zero, one every 10 "
       "milliseconds, each with its peak at 10.7 volts and a short flat gap at zero near each crossing of the "
       "source. A thin dashed line shows the size of the source voltage above them.")


def v(t_ms: float) -> float:
    return V_P * math.sin(2 * math.pi * F_MAINS * t_ms / 1000)


@figure("e2-03-rectified", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def rectified(a, b):
    f = ph.Frame(a, (0, 40), (-14, 14), box=(0, 0, 2.1, 1.4))
    f.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[-12.7, 0, 12.7],
           yticklabels=["-12.7", "0", "12.7"], xat=-14, grid=False)
    a.path([f(0, 0), f(40, 0)], color="light", width=style.GRID)
    f.curve(v, 0, 40, n=400)
    a.caption = "the source"
    g = ph.Frame(b, (0, 40), (0, 14), box=(0, 0, 2.1, 1.4))
    g.axes("t", r"v_\mathrm{L}", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[0, 10.7, 12.7],
           yticklabels=["0", "10.7", "12.7"], grid=False)
    g.curve(lambda t: abs(v(t)), 0, 40, color="muted", width=style.CTRL, dash="dashed", n=400)
    g.curve(lambda t: max(abs(v(t)) - 2 * V_F, 0.0), 0, 40, n=800)
    b.caption = "the load"
