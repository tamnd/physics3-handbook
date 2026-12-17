"""M1, Chapter 1, fig:fall-time-vs-height. The time of a fall from rest, t = sqrt(2h/g), on the Earth and the Moon.

g = 9.81 m/s^2 on the Earth and 1.62 m/s^2 on the Moon. The points are the five mean times of Harnsoongnoen et al. 2024
(FALL in _m1_01.py), with the standard uncertainty SD/sqrt(3) as a bar (smaller than the point for most).
"""

import math

from _m1_01 import FALL_H, FALL_T, G_MODEL, Frame, fall_stats

from phb.figlib import WIDE, figure, style

G_MOON = 1.62
assert abs(math.sqrt(2 * 1.6 / G_MOON) - 1.4) < 0.01 and abs(math.sqrt(2 * 1.6 / G_MODEL) - 0.57) < 0.01

ALT = ("A graph of the time of a fall in seconds against the height in metres, from 0 to 1.6 metres. The curve for "
       "the Moon rises to 1.4 seconds; the curve for the Earth, below it, rises to 0.57 seconds. Five measured points "
       "lie on the Earth curve between 0.6 and 1.4 metres.")


@figure("m1-01-fall-time-vs-height", size=(WIDE, 2.5), alt=ALT)
def falltime(c):
    f = Frame(c, (0, 1.7), (0, 1.55), (0, 0, 8.0, 4.4))
    f.axes(xlabel="h\\,(\\mathrm{m})", ylabel="t\\,(\\mathrm{s})", xticks=[0.5, 1.0, 1.5], yticks=[0.5, 1.0, 1.5],
           xticklabels=["0.5", "1", "1.5"], yticklabels=["0.5", "1", "1.5"])
    c.curve(f.fn(lambda h: math.sqrt(2 * h / G_MOON), 0, 1.6), color="series2")
    c.curve(f.fn(lambda h: math.sqrt(2 * h / G_MODEL), 0, 1.6), color="series1")
    st, _, _ = fall_stats()
    for h, t, s in zip(FALL_H, FALL_T, st):
        f.errbar(h, t, sy=s)
        c.point(f(h, t), color="ink", r=1.5)
    c.label(f(1.6, math.sqrt(2 * 1.6 / G_MOON)), "\\text{Moon}", pos="right", color="series2", math=True)
    c.label(f(1.6, math.sqrt(2 * 1.6 / G_MODEL)), "\\text{Earth}", pos="right", color="series1", math=True)
