"""F5, Chapter 6, fig:ode-rk4. The four slopes of one RK4 step, and the errors of three methods against the step.

(a) One step of y' = y from y(0) = 1 with h = 1: the exact curve e^t, and short segments of the slopes k1 = 1 at
(0, 1), k2 = 1.5 at (1/2, 3/2), k3 = 1.75 at (1/2, 7/4) and k4 = 2.75 at (1, 11/4), each drawn over 0.24 in t about
its point. The hollow accent dot is the result 1 + (1 + 3 + 3.5 + 2.75)/6 = 2.7083. (b) The size of the error of
y(10) for y'' = -y from y = 1 at rest, against the step h = 0.2, 0.1, 0.05, 0.025 and 0.0125, for Euler's method
(hollow ink dots), the midpoint method (ink dots) and RK4 (accent dots), from oscillator_errors of _f5_06, which repeats
ExampleStep; both axes are base-10 logarithms. The dashed guide lines have the slopes 1, 2 and 4.
"""

import math

from _f5_06 import oscillator_errors, step

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def grow(t, y, dy):
    dy[0] = y[0]


K = [1.0, 1.5, 1.75, 2.75]
AT = [(0, 1), (0.5, 1.5), (0.5, 1.75), (1, 2.75)]
Y1 = step(grow, 0, [1.0], 1.0)[0]
assert f"{Y1:.4f}" == "2.7083"
ERR = oscillator_errors()
assert f"{ERR['rk4'][4][1]:.3e}" == "-1.089e-09"


def lg(x):
    return math.log10(abs(x))


ALT = ("Two panels. Left: axes t from about -0.2 to 1.2, with ticks at 0, 1/2 and 1, and y from 1 to 3. A black "
       "curve rises, passing 1 at t = 0 and about 2.72 at t = 1. Four short accent segments show slopes: k1 at the "
       "start on the curve, k2 and k3 one above the other at t = 0.5, near 1.5 and 1.75, and k4 at t = 1, near 2.75,"
       " the steepest. A hollow accent dot at t = 1 sits just below the curve, at about 2.71. Right: the size of the"
       " error against the step, both on logarithmic scales, the step from 0.01 to 0.2 and the error from 10 to the "
       "-9 to 1. Three rows of five dots each fall to the left. Hollow black dots, labelled Euler, fall from about "
       "1.6 to about 0.05. Black dots, labelled midpoint, fall faster, from about 0.03 to about 10 to the -4. Accent"
       " dots, labelled RK4, fall fastest, from about 5 times 10 to the -5 to about 10 to the -9. A dashed guide "
       "line runs beside each row with the same slope.")


@figure("f5-06-rk4", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def rk4_fig(a, b):
    g = ph.Frame(a, (-0.25, 1.25), (0.8, 3.1), box=(0, 0, 2.1, 1.8))
    g.axes("t", "y", "", "", xticks=[0, 0.5, 1], xticklabels=["0", "\\tfrac12", "1"],
           yticks=[1, 2, 3], grid=False)
    g.curve(math.exp, -0.2, 1.15, color="ink", width=style.CTRL)
    for i, ((t, y), k) in enumerate(zip(AT, K)):
        g.curve(([t - 0.12, t + 0.12], [y - 0.12 * k, y + 0.12 * k]), color="accent", width=style.VECTOR)
        g.point(t, y, r=1.0, color="accent")
        a.label(g(t, y), f"k_{i + 1}", pos="above left" if i != 1 else "below right", color="accent")
    g.point(1, Y1, r=2.2, color="accent", hollow=True)
    a.caption = "one step"
    h = ph.Frame(b, (-2.0, -0.6), (-9.6, 0.6), box=(0, 0, 2.3, 1.8))
    h.axes("h", "|\\text{error}|", "", "", xticks=[-2, -1],
           xticklabels=["10^{-2}", "10^{-1}"], yticks=[-8, -6, -4, -2, 0],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False)
    marks = {"euler": dict(hollow=True), "midpoint": dict(), "rk4": dict(color="accent")}
    for name, order in (("euler", 1), ("midpoint", 2), ("rk4", 4)):
        pts = [(lg(hh), lg(e)) for hh, e in ERR[name]]
        for x, y in pts:
            h.point(x, y, r=1.8, **marks[name])
        x0, y0 = pts[-1]
        h.curve(([x0, pts[0][0]], [y0 + 0.6, y0 + 0.6 + order * (pts[0][0] - x0)]), color="ink",
                width=style.CONSTR, dash="dashed")
    b.text(h(*[(lg(hh), lg(e)) for hh, e in ERR["euler"]][0]), "Euler", pos="right")
    b.text(h(*[(lg(hh), lg(e)) for hh, e in ERR["midpoint"]][0]), "midpoint", pos="right")
    b.text(h(*[(lg(hh), lg(e)) for hh, e in ERR["rk4"]][0]), "RK4", pos="right", color="accent")
    b.caption = "the errors"
