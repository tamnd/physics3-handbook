"""F4, Chapter 5, fig:lpl-lab-ring. The ring of the lab, from the model, sampled as the board samples it.

The model is vstep of _f4_05 (R = 200 ohm in all, L = 100 mH, C = 1.0 uF, 5.0 V), with no noise and no rounding: it
is not a measurement. (a) The curve (ink) over 0 to 6 ms, its values every 110 us from t = 0 (accent dots) and the
level of 5 V (dashed). The highest sample reads 6.7310 V at 1.10 ms. (b) The heights A = |v_C - 5 V| of the first five
extremes, each from the parabola through the extreme sample and its two neighbours, on a logarithmic scale: 1.7515,
0.6159, 0.2157, 0.0758 and 0.0266 V at 1.0486, 2.0983, 3.1435, 4.19 and 5.24 ms (asserted). The line is the exact
5 e^(-alpha t), of the slope -alpha, falling by e^(-pi/3) = 0.351 in each half period.
"""

import math

import numpy as np
from _f4_05 import ALPHA, V0, vstep

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT = 0.11e-3
TS = np.arange(0, 55) * DT
VS = vstep(TS)
k = int(np.argmax(VS))
assert round(TS[k] * 1e3, 2) == 1.10 and round(float(VS[k]), 4) == 6.7310
T = np.linspace(0, 6e-3, 1201)
V = vstep(T)


def extremes():
    out = []
    d = VS - V0
    for i in range(1, len(VS) - 1):
        if abs(d[i]) >= abs(d[i - 1]) and abs(d[i]) > abs(d[i + 1]) and d[i] * d[i - 1] > 0 and d[i] * d[i + 1] > 0:
            y0, y1, y2 = d[i - 1], d[i], d[i + 1]
            den = y0 - 2 * y1 + y2
            u = 0.5 * (y0 - y2) / den
            out.append(((TS[i] + u * DT) * 1e3, abs(y1 - 0.25 * (y0 - y2) * u)))
    return out[:5]


EX = extremes()
WANT = [(1.0486, 1.7515), (2.0983, 0.6159), (3.1435, 0.2157)]
for (t, a), (tw, aw) in zip(EX, WANT):
    assert abs(t - tw) < 6e-4 and abs(a - aw) < 6e-5, (t, a)
assert len(EX) == 5 and abs(EX[3][1] - 0.0758) < 3e-4 and abs(EX[4][1] - 0.0266) < 3e-4
assert round(math.exp(-math.pi / 3), 3) == 0.351

ALT = ("(a) A graph of the capacitor voltage against time from 0 to 6 milliseconds: a curve that rises past a "
       "dashed level of 5 volts to about 6.75 volts and rings down towards 5, with a coloured dot on it every 0.11 "
       "milliseconds. (b) A graph of the heights of the swings above or below 5 volts against time, on a "
       "logarithmic scale from 0.01 to 3 volts. Five dots, at about 1.75, 0.62, 0.22, 0.076 and 0.027 volts, fall "
       "on a straight falling line.")


@figure("f4-05-lab-ring", size=(FULL, 2.0), panels=2, ratios=(1.4, 1.0), share=False, alt=ALT)
def lab_ring(a, b):
    f = ph.Frame(a, (0, 6), (0, 7.5), box=(0, 0, 2.6, 1.55))
    f.axes("t", "v_C", "ms", "V", xticks=[0, 2, 4, 6], yticks=[0, 5], grid=False)
    a.path([f(0, 5), f(6, 5)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, V), color="ink", width=style.VECTOR)
    for t, v in zip(TS, VS):
        f.point(t * 1e3, v, r=1.1, color="accent")
    a.caption = "the ring and the samples"

    g = ph.Frame(b, (0, 6), (-2.0, 0.6), box=(0, 0, 1.7, 1.55))
    g.axes("t", "A", "ms", "V", xticks=[0, 2, 4, 6], yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"],
           grid=False)
    tl = np.array([0.4, 6.0])
    g.curve((tl, np.log10(V0 * np.exp(-ALPHA * tl * 1e-3))), color="ink", width=style.VECTOR)
    for t, h in EX:
        g.point(t, math.log10(h), r=1.8, color="accent")
    b.label(g(3.4, -0.3), "5\\,\\mathrm{V}\\,e^{-\\alpha t}", pos="right", size="small")
    b.caption = "the heights of the extremes"
