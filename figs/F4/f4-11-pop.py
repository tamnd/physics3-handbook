"""F4, Chapter 11, fig:grn-pop. A balloon pop heard by two phones, by the retarded Green's function eq:grn-retarded.

From _f4_11: sound at c = 343 m/s, the phones at 2.0 m and 5.0 m. (a) The plane of r (m) and t (ms): the line
t = r/c in the accent, the phones as thin upright lines, and the dots where the sound meets them, 5.83 ms and
14.58 ms (asserted). (b) The pressure at the phones against t, in units of the near one: the same short pulse (drawn
as a Gaussian 0.15 ms wide) at 5.83 ms with height 1 and at 14.58 ms with height 2.0/5.0 = 0.40, 8.75 ms later,
7.96 dB weaker (asserted).
"""

import math

import numpy as np

from _f4_11 import CS, PHONES

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ARRIVE = [1e3 * r / CS for r in PHONES]
HEIGHT = [PHONES[0] / r for r in PHONES]
SIG = 0.15
TS = np.linspace(0, 20, 8001)
assert [round(t, 2) for t in ARRIVE] == [5.83, 14.58] and round(ARRIVE[1] - ARRIVE[0], 2) == 8.75
assert HEIGHT == [1.0, 0.4] and round(20 * math.log10(PHONES[1] / PHONES[0]), 2) == 7.96


def pressure(t):
    return sum(h * np.exp(-((t - a) / SIG) ** 2 / 2) for a, h in zip(ARRIVE, HEIGHT))


ALT = ("(a) The plane of the distance from the pop, up to 6 metres, and the time, up to 18 milliseconds: the sound "
       "lies on a straight line from the origin, and meets the phones at 2 and 5 metres at 5.83 and 14.58 "
       "milliseconds, two dots. (b) The pressure at the two phones against the time: a short spike of height 1 at "
       "5.83 milliseconds, and the same spike, 0.40 as high, 8.75 milliseconds later.")


@figure("f4-11-pop", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def pop(a, b):
    f = ph.Frame(a, (0, 6), (0, 18), box=(0, 0, 2.4, 1.6))
    f.axes("r", "t", "m", "ms", xticks=[0, 2, 4, 5, 6], yticks=[0, 5, 10, 15], grid=False)
    for r in PHONES:
        a.path([f(r, 0), f(r, 18)], color="ink", width=style.CONSTR)
    f.curve(([0, 6], [0, 6e3 / CS]), color="accent", width=style.CURVE)
    for r, t in zip(PHONES, ARRIVE):
        f.point(r, t, color="accent", r=1.8)
        a.label(f(r, t), f"{t:.2f}\\,\\mathrm{{ms}}", pos="left", size="small", gap=4)
    a.label(f(5.6, 6e3 / CS * 5.6 / 6), "r = ct", pos="below right", size="small", gap=2)
    a.caption = "the light cone"

    g = ph.Frame(b, (0, 20), (0, 1.3), box=(0, 0, 2.4, 1.6))
    g.axes("t", "p", "ms", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.4, 1], yticklabels=["0", "0.40", "1"],
           grid=False)
    g.curve((TS, pressure(TS)), color="accent", width=style.CURVE)
    ph.dimension(b, g(ARRIVE[0], 1.15), g(ARRIVE[1], 1.15), "8.75\\,\\mathrm{ms}")
    b.caption = "at the phones"
