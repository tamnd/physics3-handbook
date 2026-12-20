"""M2, Chapter 9, fig:fou-sampling. A signal x(t) (a sum of two tones) recorded at the times t_n = n Delta t: the
N = 16 samples x_n = x(n Delta t) of a record of length N Delta t. The tones have 2 and 5 cycles in the record."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A smooth wavy curve over a record, and 16 dots on it at equal steps in time. Vertical lines join each dot "
       "to the axis. The step between two dots is marked Delta t, and the length of the whole record, 16 steps, is "
       "marked N Delta t.")

N = 16


def x(t):
    return 0.7 * np.sin(2 * np.pi * 2 * t / N) + 0.35 * np.cos(2 * np.pi * 5 * t / N + 0.6)


@figure("m2-09-sampling", size=(FULL, 1.9), alt=ALT)
def sampling(c):
    fr = ph.Frame(c, (-0.5, 16.8), (-1.6, 1.25), box=(0, 0, 13.5, 4.6))
    c.segment(fr(-0.5, 0), fr(16.8, 0), color="ink", width=style.AXIS)
    fr.curve(x, -0.3, 16.3, color="muted", width=style.CURVE, n=500)
    n = np.arange(N)
    for k in n:
        c.segment(fr(k, 0), fr(k, x(k)), color="accent", width=style.CTRL)
        fr.point(k, x(k), color="accent", r=1.8)
    # the step and the record length
    y = -1.25
    c.arrow(fr(4, y), fr(5, y), color="ink", width=style.CTRL)
    c.arrow(fr(5, y), fr(4, y), color="ink", width=style.CTRL)
    c.label(fr(4.5, y), "\\Delta t", pos="below", gap=2)
    y = 1.05
    c.arrow(fr(8, y), fr(16, y), color="ink", width=style.CTRL)
    c.arrow(fr(8, y), fr(0, y), color="ink", width=style.CTRL)
    c.label(fr(8, y), "N\\Delta t", pos="above", gap=2)
    c.label(fr(16.8, 0), "t", pos="below left", gap=2)
