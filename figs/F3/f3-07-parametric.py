"""F3, Chapter 7, fig:lsi-parametric. A path as a moving point, and the integrand of the line integral.

(a) The parabola r(t) = (t, 2 t^2), t from 0 to 1, from O = (0, 0) to P = (1, 2), with the point at t = 0, 0.25, 0.5,
0.75 and 1. At each point the accent arrow is r'(t) dt with dt = 0.25 (the step to the next point, to first order)
and the ink arrow is the field F = (2xy, x^2) there, drawn at 0.15 of its length. (b) The integrand F(r(t)) . r'(t)
= 8 t^3 against t; the shaded area under it is the line integral, 2 (asserted with _f3_07).
"""

import numpy as np
from _f3_07 import PATHS, f_grad, line_integral

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

P, DP = PATHS["parabola"]
TS = [0.0, 0.25, 0.5, 0.75, 1.0]
assert abs(line_integral(f_grad, P, DP) - 2.0) < 1e-12
for t in TS:
    assert abs(float(np.dot(f_grad(*P(t)), DP(t))) - 8 * t**3) < 1e-12

ALT = ("(a) A parabola from the origin O up to the point P at x equal to 1 and y equal to 2, with five dots on it at "
       "t equal to 0, 0.25, 0.5, 0.75 and 1. From each dot an arrow in the accent colour points along the curve, "
       "longer where the curve is steeper, and an ink arrow shows the force there; the forces are small near O and "
       "large near P. (b) A graph of 8 t cubed against t from 0 to 1, rising from 0 to 8, with the area under it "
       "shaded. The area is 2.")


@figure("f3-07-parametric", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def parametric(a, b):
    a.view(-0.3, 1.9, -0.3, 2.6)
    a.axes(-0.2, 1.4, -0.2, 2.3, xlabel="x", ylabel="y", xticks=[1], yticks=[1, 2])
    a.path([P(t) for t in np.linspace(0, 1, 101)], color="muted", width=style.CURVE)
    for t in TS:
        p = P(t)
        if t < 1:
            a.path([p, p + 0.25 * DP(t)], color="accent", width=style.VECTOR, arrow="->")
        ph.force(a, p, 0.15 * f_grad(*p), color="ink", width=style.VECTOR)
        a.point(p, color="ink")
    a.label(P(0.0), "O", pos="below left", gap=5)
    a.label(P(1.0), "P", pos="left", gap=4)
    a.label(P(0.5) + 0.125 * DP(0.5), r"\mathbf{r}'(t)\,\mathrm{d}t", pos="left", color="accent", gap=3)
    a.label(P(0.75) + 0.15 * f_grad(*P(0.75)), r"\mathbf{F}", pos="right", gap=2)
    a.caption = "a moving point"

    f = ph.Frame(b, (0, 1.0), (0, 8.0), box=(0, 0, 2.6, 2.0))
    f.axes("t", "", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 2, 4, 6, 8])
    ts = np.linspace(0, 1, 101)
    b.path(list(f.pts(ts, 8 * ts**3)) + [f(1, 0), f(0, 0)], color=None, fill=tint("accent", 0.8), closed=True)
    f.curve(lambda t: 8 * t**3, color="accent", width=style.CURVE)
    b.label(f(0.55, 4.6), r"\mathbf{F}\cdot\mathbf{r}'(t) = 8t^3", pos="left", size="footnotesize")
    b.label(f(0.8, 1.2), r"2", pos="center", size="footnotesize")
    b.caption = "the integrand"
