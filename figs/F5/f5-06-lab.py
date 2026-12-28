"""F5, Chapter 6, fig:ode-lab. The cost of the full model of comet 2P/Encke, and the length of its adaptive step.

(a) The error after ten years in km against the slopes computed, both on base-10 logarithmic scales, for the full model
(the Sun, the eight planets, the jets and relativity): the adaptive step with the tolerances 1e-9 to 1e-14 (accent)
and the fixed RK4 step of 1 to 1/16 days (ink). COST is the output of ExampleRun_cost in examples/F5/rk4, whose
numbers the test checks; the runs are too slow to repeat in pure Python here. (b) The length H that the solver holds
for its next step, in days on a logarithmic scale, after each step kept, against the years since 2017 Jan 1, with the
tolerance 1e-12: the Sun by itself (ink) and the full model (accent). It repeats Run of encke.go through Solver of
_f5_06. H is not the length of a step cut short at a row of the data.
"""

import math

from _f5_06 import PLANETS, Solver, model_func, read_vectors

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# ExampleRun_cost: (steps, lost, slopes, error after ten years in km)
COST = {"adaptive": [(1803, 28, 21972, 89343), (2717, 5, 32664, 10690), (4158, 2, 49920, 1125),
                     (6461, 1, 77544, 114), (10163, 1, 121968, 13), (15985, 2, 191844, 3)],
        "fixed": [(3650, 0, 14600, 143763), (7300, 0, 29200, 4589), (14600, 0, 58400, 148), (29200, 0, 116800, 4),
                  (58400, 0, 233600, 2)]}
assert all(c[2] == 12 * (c[0] + c[1]) for c in COST["adaptive"]) and all(c[2] == 4 * c[0] for c in COST["fixed"])

DATA = read_vectors()
JD0 = DATA["encke"][0][0]


def held(bodies, use_jets, use_gr):
    """The time in years and the step H held by the solver after each step kept, as Run does it."""
    y = []
    for b in bodies + ["encke"]:
        _, x, v = DATA[b][0]
        y += x + v
    s = Solver(model_func(bodies, use_jets, use_gr), JD0, y, 1.0, 1e-12)
    ts, hs = [], []
    for row in DATA["encke"][1:]:
        while s.t < row[0]:
            s.advance(row[0])
            ts.append((s.t - JD0) / 365.25)
            hs.append(s.h)
    return ts, hs, s.steps


SUN = held(["sun"], False, False)
FULLM = held(["sun"] + PLANETS, True, True)
assert SUN[2] == 2121 and FULLM[2] == 6461

ALT = ("Two panels. Left: the error after ten years in km on a logarithmic scale from 1 to 10 to the 5, against the "
       "slopes computed on a logarithmic scale from 10 to the 4 to 3 times 10 to the 5. Six accent dots joined by a "
       "line, labelled adaptive, fall from about 9 times 10 to the 4 km at 2 times 10 to the 4 slopes to 3 km at "
       "about 1.9 times 10 to the 5. Five black dots joined by a line, labelled fixed step, fall from "
       "about 1.4 times 10 to the 5 km at 1.5 times 10 to the 4 slopes to 2 km at 2.3 times 10 to the 5. The black "
       "line lies below the accent line over their common range. Right: the step in days on a logarithmic scale "
       "from 1/10 to 100, against time in years from 0 to 10. A black curve, labelled Sun, falls to about 0.15 "
       "days in three sharp dips near 0.2, 3.5 and 6.8 years, and rises to about 10 days between them. An accent "
       "curve, labelled full model, swings between about 0.4 and 0.8 days about 43 times, all through the ten years.")


@figure("f5-06-lab", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab(a, b):
    g = ph.Frame(a, (4.0, 5.5), (-0.3, 5.4), box=(0, 0, 2.3, 1.8))
    g.axes("\\text{slopes}", "\\text{error}", "", "km", xticks=[4, math.log10(3e4), 5],
           yticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["10^{4}", "3 \\times 10^{4}", "10^{5}"],
           yticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"], grid=False, xat=-0.3)
    for key, color in (("fixed", "ink"), ("adaptive", "accent")):
        xs = [math.log10(c[2]) for c in COST[key]]
        ys = [math.log10(c[3]) for c in COST[key]]
        g.curve((xs, ys), color=color, width=style.CONSTR)
        for x, y in zip(xs, ys):
            g.point(x, y, r=1.4, color=color)
    a.text(g(4.75, 3.6), "adaptive", pos="right", color="accent")
    a.text(g(4.12, 1.2), "fixed step", pos="right")
    a.caption = "the cost"
    h = ph.Frame(b, (0, 10.3), (-1.6, 2.2), box=(0, 0, 2.3, 1.8))
    h.axes("t", "H", "yr", "d", xticks=[0, 2, 4, 6, 8, 10], yticks=[-1, 0, 1, 2],
           yticklabels=["\\tfrac{1}{10}", "1", "10", "100"], grid=False, xat=-1.6)
    for (ts, hs, _), color, k in ((SUN, "ink", 1), (FULLM, "accent", 3)):
        h.curve((ts[::k], [math.log10(s) for s in hs[::k]]), color=color, width=style.CTRL)
    b.text(h(2.0, 1.15), "Sun", pos="above")
    b.text(h(5.15, -0.98), "full model", pos="below", color="accent")
    b.caption = "the step"
