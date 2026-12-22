"""F1, Chapter 5, fig:bpi-collapse. The period of three pendulums against the amplitude, from the exact factor
2K(k)/pi: 1 m on the Earth, 0.25 m on the Earth and 1 m on the Moon (g = 1.62 m/s^2). On the left the periods are in
seconds, three curves. On the right the same periods are in the group T sqrt(g/L), and the marks of the three
pendulums at four amplitudes fall on one curve, 2 pi times the factor.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_05 import PEND, amp_factor, pend_period

THS = [1.2 * k for k in range(101)]
MARKS = [20, 50, 80, 110]
NAMES = ["1 m, Earth", "0.25 m, Earth", "1 m, Moon"]
SHAPES = [dict(color="accent"), dict(color="ink"), dict(color="ink", hollow=True)]

ALT = ("Two graphs side by side, each against the amplitude in degrees from 0 to 120 across. The left graph shows "
       "the period in seconds, from 0 to 8 up, with three curves that rise slowly to the right: the lowest near 1, "
       "marked 0.25 m, Earth; one near 2, marked 1 m, Earth; and the highest near 5, marked 1 m, Moon. Each curve "
       "has four marks. The right graph shows T times the square root of g over L, from 0 to 10 up. One curve in "
       "the accent starts near 6.3 and rises to about 8.6, and all twelve marks of the three pendulums lie on it.")


@figure("f1-05-collapse", size=(FULL, 2.5), alt=ALT)
def collapse(c):
    a = Frame(c, (0, 120), (0, 8), (0, 0, 2.05, 1.9))
    a.axes(xlabel=r"$\theta_0$ (°)", ylabel=r"$T$ (s)", xticks=[0, 30, 60, 90, 120], yticks=[0, 2, 4, 6, 8],
           xticklabels=["0", "30", "60", "90", "120"], yticklabels=["0", "2", "4", "6", "8"])
    for (L, g), name, sh in zip(PEND, NAMES, SHAPES):
        c.path([a(th, pend_period(L, g, th)) for th in THS], color="muted", width=0.8)
        for th in MARKS:
            a.mark(th, pend_period(L, g, th), r=2.0, **sh)
        c.text(a(4, pend_period(L, g, 4)), name, pos="below right" if g < 5 else "above right", gap=4)
    b = Frame(c, (0, 120), (0, 10), (2.95, 0, 5.0, 1.9))
    b.axes(xlabel=r"$\theta_0$ (°)", xticks=[0, 30, 60, 90, 120], yticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["0", "30", "60", "90", "120"], yticklabels=["0", "2", "4", "6", "8", "10"])
    c.label((b(0, 10)[0] + 0.08, b(0, 10)[1] + 0.15), r"T\sqrt{g/L}", pos="right", gap=0)
    c.path([b(th, 2 * math.pi * amp_factor(th)) for th in THS], color="accent", width=1.0)
    for (L, g), sh in zip(PEND, SHAPES):
        for th in MARKS:
            b.mark(th, pend_period(L, g, th) * math.sqrt(g / L), r=2.0, **sh)
