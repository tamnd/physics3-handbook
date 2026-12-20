"""M2, Chapter 9, fig:fou-predict. Two bursts of the tone 440 Hz with a smooth start and end: (a) 4 cycles, about
9 ms; (b) 40 cycles, about 91 ms, drawn on the same time axis."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F0 = 440.0

ALT = ("Two short sounds drawn on the same time axis, from 0 to 100 milliseconds. (a) A burst of four cycles of a "
       "tone, about 9 milliseconds long, at the start of the axis. (b) A burst of forty cycles of the same tone, "
       "about 91 milliseconds long, that fills most of the axis.")


def burst(t, n):
    d = n / F0
    return np.where((t >= 0) & (t <= d), np.sin(2 * np.pi * F0 * t), 0.0)


@figure("m2-09-predict", size=(FULL, 1.9), alt=ALT)
def predict(c):
    t = np.linspace(0, 0.1, 6001)
    for i, (n, lab) in enumerate(((4, "(a)~4\\ \\text{cycles}"), (40, "(b)~40\\ \\text{cycles}"))):
        y0 = 1.9 - i * 2.0
        fr = ph.Frame(c, (0, 100), (-1.1, 1.1), box=(0, y0, 9, y0 + 1.4))
        c.segment(fr(0, 0), fr(100, 0), color="light", width=style.GRID)
        fr.curve((t * 1000, burst(t, n)), color="ink", width=0.5)
        c.label(fr(100, 0.6), lab, pos="right", gap=4)
        if i == 1:
            fr.axes("t", "", "ms", "", xticks=[0, 20, 40, 60, 80, 100], yticks=[], grid=False, xat=-1.1)
