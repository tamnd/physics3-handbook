"""Q1, Chapter 2, fig:fst-p-v. The momentum p/(mc) against v/c: Newton's p = mv and relativity's p = gamma m v.

The program checks the statement of the alt text that the two agree to 5 percent up to v/c = 0.3.
"""

from _q1_02 import gamma

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

Y_TOP = 5.0
B_TOP = Y_TOP / (1 + Y_TOP ** 2) ** 0.5
assert gamma(0.3) < 1.05

ALT = ("A plot of the momentum in units of m c against v over c from 0 to 1. A straight dashed line from the "
       "origin, labelled Newton, reaches 1 at v over c equal to 1. A solid curve, labelled relativity, starts on the"
       " line, stays near it up to about 0.3, and then rises above it and grows without limit near v over c equal "
       "to 1.")


@figure("q1-02-p-v", size=(WIDE, 2.4), alt=ALT)
def p_v(c):
    g = ph.Frame(c, (0, 1), (0, Y_TOP), box=(0, 0, 5.0, 2.6))
    g.axes(r"v/c", r"p/(mc)", "", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 1, 2, 3, 4, 5], grid=False)
    c.segment(g(1, 0), g(1, Y_TOP), color="light", width=style.CTRL)
    g.curve(lambda b: b, 0, 1, color="muted", width=style.VECTOR, dash="dashed")
    c.text(g(1, 1) + (-0.05, 0.05), "Newton", pos="above left", size="footnotesize", color="muted")
    g.curve(lambda b: gamma(b) * b, 0, B_TOP, color="accent", n=400)
    c.text(g(0.9, gamma(0.9) * 0.9) + (-0.08, 0.05), "relativity", pos="left", size="footnotesize",
           color="accent")
