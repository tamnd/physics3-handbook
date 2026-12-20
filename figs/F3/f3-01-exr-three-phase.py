"""F3, Chapter 1, fig:vec-exr-three-phase. The three phases of the mains (@exr:vec-three-phase).

V0 = 325 V at 50 Hz. Each phase is a third of a period behind the one before, so the complex amplitudes are V0, V0
e^{-2 pi i/3} and V0 e^{-4 pi i/3}: three arrows of one length at 120 degrees to each other. The three voltages keep
the series colours 1, 2 and 3 in both panels. Their sum is zero at every time (asserted on the samples); the figure
does not draw it, because the exercise asks for it.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V0, FREQ = 325.0, 50.0
LAGS = (0.0, 2 * math.pi / 3, 4 * math.pi / 3)
COLS = ("series1", "series2", "series3")
TT = np.linspace(0, 0.04, 401)
assert np.max(np.abs(sum(V0 * np.cos(2 * math.pi * FREQ * TT - d) for d in LAGS))) < 1e-9

ALT = ("Two panels. (a) The complex plane, with axes Re and Im. Three arrows of the same length V 0 start at the "
       "origin: V 1 along the positive real axis, V 2 at minus 120 degrees, below and to the left, and V 3 at minus "
       "240 degrees, above and to the left. Angles of 120 degrees are marked between them. (b) The three voltages, "
       "in volts from minus 325 to 325, against the time in milliseconds from 0 to 40: three cosines of the same "
       "amplitude, each shifted by a third of the period of 20 ms from the one before, in the colours of the arrows.")


@figure("f3-01-exr-three-phase", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.75), share=False, alt=ALT)
def threephase(a, b):
    a.path([(-1.25, 0), (1.35, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, -1.2), (0, 1.25)], color="ink", width=style.AXIS, arrow="->")
    a.label((1.35, 0), "\\operatorname{Re}", pos="below")
    a.label((0, 1.25), "\\operatorname{Im}", pos="right")
    tips = []
    for k, (d, col) in enumerate(zip(LAGS, COLS, strict=True)):
        tip = np.array([math.cos(-d), math.sin(-d)])
        tips.append(tip)
        a.arrow((0, 0), tip, color=col, width=style.CURVE)
        a.label(tip, f"\\tilde{{V}}_{k + 1}", pos="above" if k == 0 else math.degrees(-d), color=col)
    a.angle((0, 0), tips[1], tips[0], label="120^\\circ", r=16)
    a.angle((0, 0), tips[0], tips[2], label="120^\\circ", r=16)
    a.caption = "complex amplitudes"

    f = ph.Frame(b, (0, 40), (-400, 400), box=(0, 0, 4.2, 2.4))
    f.axes("t", "V", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[-325, 0, 325])
    for k, (d, col) in enumerate(zip(LAGS, COLS, strict=True)):
        f.curve((1000 * TT, V0 * np.cos(2 * math.pi * FREQ * TT - d)), color=col)
        t1 = 20 + 1000 * d / (2 * math.pi * FREQ)          # the crest in the second period
        b.label(f(t1, V0), f"V_{k + 1}", pos="above", color=col)
    b.caption = "the three voltages"
