"""F3, Chapter 12, fig:fod-euler-error. How the error of a method falls with the step, and steps that are too long.

(a) The size of the error at t = 30 min of Euler's method (ink) and of the improved Euler method (accent) for the
coffee of ex:fod-coffee (_f3_12), against the step h = 30 min/n for n = 3, 5, 10, 30, 100, 300, 1000 and 3000, on
logarithmic scales. The Euler error falls ten times for a step ten times shorter, from 1.376 C at h = 3 min to
0.132 C at 0.3 min, and the improved error a hundred times, from 0.0585 C to 0.000538 C (asserted): the slopes
are 1 and 2. (b) Euler's method on dy/dt = -y/tau with y(0) = 1 against t/tau, with steps h = 1.5 tau (ink, dots,
factor -0.5 per step) and h = 2.5 tau (ink, dashed, open dots, factor -1.5), and the exact exp(-t/tau) (accent).
"""

import math

import numpy as np
from _f3_12 import TA, TAU, cooling, euler, heun

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

f_cool = lambda t, T: -(T - TA) / TAU
EXACT = float(cooling(30.0))
NS = [3, 5, 10, 30, 100, 300, 1000, 3000]
HS = [30.0 / n for n in NS]
EU = [abs(euler(f_cool, 80.0, 30.0 / n, n)[-1] - EXACT) for n in NS]
HE = [abs(heun(f_cool, 80.0, 30.0 / n, n)[-1] - EXACT) for n in NS]
assert round(EU[2], 3) == 1.376 and round(EU[4], 3) == 0.132
assert round(HE[2], 4) == 0.0585 and round(HE[4], 6) == 0.000538

ALT = ("(a) A graph with logarithmic scales of the error at 30 minutes against the step, from 0.01 to 10 minutes. The"
       " points of Euler's method lie on a straight line that falls by one power of ten for each power of ten of the "
       "step. The points of the improved method lie much lower, on a line twice as steep. (b) Steps that are too "
       "long, on a decay. The exact curve falls smoothly from 1 toward zero. Steps of one and a half time constants "
       "jump from 1 to minus 0.5, then to 0.25 and on, changing sign at each step but shrinking. Steps of two and a "
       "half time constants jump from 1 to minus 1.5, then to 2.25 and to minus 3.4, growing.")


@figure("f3-12-euler-error", size=(FULL, 2.25), panels=2, share=False, alt=ALT)
def euler_error(a, b):
    f = ph.Frame(a, (-2, 1), (-7, 1), box=(0, 0, 2.3, 1.7))
    f.axes("h", "|\\mathrm{error}|", "min", "^\\circ C", xticks=[-2, -1, 0, 1],
           xticklabels=["0.01", "0.1", "1", "10"], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False)
    lx = [math.log10(h) for h in HS]
    f.curve((lx, [math.log10(e) for e in EU]), color="ink", width=style.VECTOR)
    f.curve((lx, [math.log10(e) for e in HE]), color="accent")
    for x, e1, e2 in zip(lx, EU, HE):
        f.point(x, math.log10(e1), r=1.6)
        f.point(x, math.log10(e2), r=1.6, color="accent")
    a.text(f(-1.4, -1.6), "Euler", pos="above")
    a.text(f(-0.3, -4.6), "improved", pos="below right")
    a.caption = "error against step"

    g = ph.Frame(b, (0, 7.5), (-4, 3), box=(0, 0, 2.3, 1.7))
    g.axes("t/\\tau", "y", "", "", xticks=[0, 1.5, 3, 4.5, 6, 7.5], yticks=[-4, -2, 0, 2], grid=False, xat=-4)
    b.segment(g(0, 0), g(7.5, 0), color="muted", width=style.CONSTR)
    g.curve(lambda x: math.exp(-x), 0, 7.5, color="accent")
    for k, dash, hollow in ((1.5, "solid", False), (2.5, "dashed", True)):
        n = int(round(7.5 / k))
        ys = [(1 - k) ** i for i in range(n + 1)]
        xs = [k * i for i in range(n + 1)]
        b.path(g.pts(xs, ys), color="ink", width=style.VECTOR, dash=dash)
        for x, y in zip(xs, ys):
            g.point(x, y, r=1.7, hollow=hollow)
    b.caption = "steps too long"
