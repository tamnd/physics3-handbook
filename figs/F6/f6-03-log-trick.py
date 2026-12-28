"""F6, Chapter 3, fig:nlf-log-trick. The simulated decay fitted two ways.

The 31 readings of the simulated decay (A = 1, tau = 0.8 s, u = 0.02, rounded to 0.001) with their error bars. The
solid curve is the least-squares fit of A exp(-t/tau) by LM, A = 0.9996 and tau = 0.8003 s; the dashed one is the
old trick, a straight line through (t, ln y), which gives tau = 0.916 s. (a) The readings. (b) The same on the
logarithmic scale, with the bars ln(y - u) to ln(y + u): the half-bars grow from 0.02 at the start to more than 0.5 near the end, but
the trick gives every point the same weight, and it leaves out the last reading, -0.026, which has no logarithm.
"""
import math

from _f6_03 import DECAY_Y, LOG_A, LOG_TAU, PD, T, U, decay

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert DECAY_Y[-1] < 0 and all(y > 0 for y in DECAY_Y[:-1])
BARS = [(math.log(y - U) if y > U else None, math.log(y + U)) for y in DECAY_Y[:-1]]
assert all(lo is not None for lo, _ in BARS)
assert round(max(math.log(y + U) - math.log(y - U) for y in DECAY_Y[:-1]) / 2, 2) == 0.57

ALT = ("Two graphs of the same 31 readings against time from 0 to 3 s. (a) Readings with short error bars fall "
       "from 1 to near 0; a solid curve passes through them, and a dashed curve starts lower, at about 0.87, and "
       "lies above the solid one after one second. (b) The logarithm of the readings: the points fall along a "
       "straight line at first, then scatter widely, with error bars that grow long toward 3 s. The solid line "
       "falls steeper than the dashed one. A small arrow at 3 s at the bottom marks the last reading, which is "
       "below zero and has no point.")


@figure("f6-03-log-trick", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def logtrick(a, b):
    f = ph.Frame(a, (0, 3), (-0.05, 1.05), box=(0, 0, 2.3, 1.7))
    f.axes("t", "y", "s", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False, over=0.1)
    a.segment(f(0, 0), f(3, 0), color="light", width=style.GRID)
    f.curve(lambda t: decay(t, [LOG_A, LOG_TAU]), color="ink", dash="dashed", width=style.VECTOR)
    f.curve(lambda t: decay(t, PD), color="accent")
    f.errorbars(T, DECAY_Y, yerr=U, r=1.2, cap=2.0)
    a.caption = "the readings"
    g = ph.Frame(b, (0, 3), (-4.5, 0.3), box=(0, 0, 2.3, 1.7))
    g.axes("t", "\\ln y", "s", "", xticks=[0, 1, 2, 3], yticks=[-4, -3, -2, -1, 0], grid=False, over=0.1)
    g.curve(lambda t: math.log(LOG_A) - t / LOG_TAU, color="ink", dash="dashed", width=style.VECTOR)
    g.curve(lambda t: math.log(PD[0]) - t / PD[1], color="accent")
    for t, y, (lo, hi) in zip(T, DECAY_Y, BARS):
        b.segment(g(t, lo), g(t, hi), color="ink", width=style.CTRL)
        g.point(t, math.log(y), r=1.2, color="ink")
    b.arrow(g(3, -3.85), g(3, -4.45), color="ink", width=style.CTRL)
    b.caption = "on a log scale"
