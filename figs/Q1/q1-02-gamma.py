"""Q1, Chapter 2, fig:fst-gamma. The Lorentz factor gamma = 1/sqrt(1 - v^2/c^2) against v/c.

The program checks the numbers of the alt text and the text: gamma is 1.155 at 0.5, 2.294 at 0.9 and 7.09 at 0.99.
"""

from _q1_02 import gamma

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

Y_TOP = 8.0
B_TOP = (1 - 1 / Y_TOP ** 2) ** 0.5
MARKS = [(0.5, gamma(0.5)), (0.9, gamma(0.9)), (0.99, gamma(0.99))]
assert [f"{g:.4g}" for _, g in MARKS] == ["1.155", "2.294", "7.089"]
assert gamma(0.5) < 1.2

ALT = ("A plot of the Lorentz factor gamma against v over c from 0 to 1. The curve starts at 1, stays below 1.2 up"
       " to 0.5, passes 2.29 at 0.9 and rises steeply toward a dashed vertical line at v over c equal to 1. Points"
       " mark the values at 0.5, 0.9 and 0.99.")


@figure("q1-02-gamma", size=(WIDE, 2.4), alt=ALT)
def gamma_plot(c):
    g = ph.Frame(c, (0, 1), (0, Y_TOP), box=(0, 0, 5.0, 2.6))
    g.axes(r"v/c", r"\gamma", "", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 2, 4, 6, 8], grid=False)
    c.segment(g(1, 0), g(1, Y_TOP), color="muted", width=style.CTRL, dash="dashed")
    c.segment(g(0, 1), g(1, 1), color="light", width=style.CTRL)
    g.curve(lambda b: gamma(b), 0, B_TOP, color="accent", n=400)
    for (b, v), pos in zip(MARKS, ("above left", "above left", "left")):
        g.point(b, v, color="accent", r=2.4)
        c.label(g(b, v), f"{v:.3g}" if v > 3 else f"{v:.2f}", pos=pos, size="footnotesize")
