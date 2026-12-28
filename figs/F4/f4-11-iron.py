"""F4, Chapter 11, fig:grn-iron. A copper rod after a touch of 10 J from a soldering iron, by eq:grn-heat.

The rod of _f4_11: copper 4.0 mm across, D = 1.162e-4 m^2/s, rho cp A = 43.35 J/(K m), Q = 10 J at x = 0, t = 0.
(a) The rise along the rod, x from -8 cm to 8 cm, after 1 s (dashed), 4 s (accent) and 16 s (dotted): the peak at
x = 0 is 6.04, 3.02 and 1.51 K (asserted), halving each time the time grows fourfold. (b) The rise at the sensors at
3 cm (accent) and 6 cm (dashed) against the time, 0 to 40 s; they are warmest at x^2/(2D) = 3.87 s and 15.5 s, by
1.86 K and 0.93 K (asserted, against the largest value on a step of 0.01 s), the dots.
"""

import math

import numpy as np

from _f4_11 import RD, rod_t

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = np.linspace(-0.08, 0.08, 801)
TS = np.linspace(0, 40, 4001)
TIMES = [(1.0, "ink", "dashed", style.VECTOR, (0.012, 5.6)), (4.0, "accent", "solid", style.CURVE, (0.026, 3.0)),
         (16.0, "ink", "dotted", style.VECTOR, (0.055, 1.55))]
SENSORS = [(0.03, "accent", "solid", style.CURVE), (0.06, "ink", "dashed", style.VECTOR)]
PEAKS = [(x * x / (2 * RD), float(rod_t(x, x * x / (2 * RD)))) for x, *_ in SENSORS]

assert [round(float(rod_t(0, t)), 2) for t, *_ in TIMES] == [6.04, 3.02, 1.51]
assert [round(t, 2) for t, _ in PEAKS] == [3.87, 15.48] and [round(T, 2) for _, T in PEAKS] == [1.86, 0.93]
for (x, *_), (tp, Tp) in zip(SENSORS, PEAKS):
    ys = rod_t(x, TS)
    assert abs(float(TS[np.argmax(ys)]) - tp) < 0.01 and abs(float(ys.max()) - Tp) < 1e-4
assert abs(PEAKS[0][1] - 10 / (43.35 * 0.03 * math.sqrt(2 * math.pi * math.e))) < 2e-3

ALT = ("(a) The rise of temperature along a copper rod, from 8 centimetres on one side of the touch to 8 on the "
       "other, after 1, 4 and 16 seconds: three bells centred on the touch, each lower and wider than the one "
       "before, 6.04, 3.02 and 1.51 kelvin high. (b) The rise at two sensors against the time, up to 40 seconds: the "
       "one at 3 centimetres rises fast to 1.86 kelvin at 3.87 seconds and falls slowly; the one at 6 centimetres "
       "rises late and slowly to 0.93 kelvin at 15.5 seconds.")


@figure("f4-11-iron", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def iron(a, b):
    f = ph.Frame(a, (-8, 8), (0, 7), box=(0, 0, 2.4, 1.6))
    f.axes("x", "T", "cm", "K", xticks=[-8, -4, 0, 4, 8], yticks=[0, 2, 4, 6], grid=False)
    for t, color, dash, width, (lx, ly) in TIMES:
        f.curve((100 * XS, rod_t(XS, t)), color=color, dash=dash, width=width)
        a.label(f(100 * lx, ly), f"{t:.0f}\\,\\mathrm{{s}}", pos="right", size="small", gap=2)
    a.caption = "along the rod"

    g = ph.Frame(b, (0, 40), (0, 2.2), box=(0, 0, 2.4, 1.6))
    g.axes("t", "T", "s", "K", xticks=[0, 10, 20, 30, 40], yticks=[0, 1, 2], grid=False)
    for (x, color, dash, width), (tp, Tp), pos in zip(SENSORS, PEAKS, ("above right", "below")):
        g.curve((TS, rod_t(x, TS)), color=color, dash=dash, width=width)
        g.point(tp, Tp, color=color, r=1.8)
        b.label(g(tp, Tp), f"{Tp:.2f}\\,\\mathrm{{K}}", pos=pos, size="small", gap=3)
    b.label(g(32, 1.0), "3\\,\\mathrm{cm}", pos="above", size="small", gap=3)
    b.label(g(25, 0.62), "6\\,\\mathrm{cm}", pos="right", size="small", gap=2)
    b.caption = "at two sensors"
