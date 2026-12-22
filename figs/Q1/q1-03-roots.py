"""Q1, Chapter 3, fig:bbr-roots. The line y = x and the curves y = 3(1 - e^-x) and y = 5(1 - e^-x); the crossings
other than x = 0 are the peaks of B_nu (2.821) and of B_lambda (4.965).

The program checks the roots by iteration of x = a(1 - e^-x) and the Newton steps of the text from x0 = 5.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def root(a: float) -> float:
    x = a
    for _ in range(200):
        x = a * (1 - math.exp(-x))
    return x


X3, X5 = root(3), root(5)
assert f"{X3:.6f}" == "2.821439" and f"{X5:.6f}" == "4.965114"
STEPS, X = [], 5.0
for _ in range(3):
    X = X - (X - 5 * (1 - math.exp(-X))) / (1 - 5 * math.exp(-X))
    STEPS.append(X)
assert [f"{STEPS[0]:.6f}", f"{STEPS[1]:.7f}", f"{STEPS[2]:.9f}"] == ["4.965136", "4.9651142", "4.965114232"]

ALT = ("A plot of y against x, both from 0 to 6. A straight line y = x rises from the origin. Two curves, labelled "
       "3 times 1 minus e to the minus x and 5 times 1 minus e to the minus x, start at the origin more steeply than "
       "the line and level off toward 3 and 5. Each curve crosses the line again at a dot: the lower curve at x = "
       "2.821 and the upper curve at x = 4.965, with dotted vertical lines down to the x axis.")


@figure("q1-03-roots", size=(WIDE, 2.6), alt=ALT)
def roots(c):
    g = ph.Frame(c, (0, 6), (0, 6), box=(0, 0, 5.0, 3.6))
    g.axes("x", "y", "", "", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 2, 4, 6])
    g.curve(lambda x: x, 0, 6, color="ink", width=style.VECTOR)
    c.text(g(5.6, 5.6), "$y = x$", pos="left", size="footnotesize")
    for a, x, col, ly in ((3, X3, "series1", 2.5), (5, X5, "series2", 5.2)):
        g.curve(lambda t, a=a: a * (1 - math.exp(-t)), 0, 6, color=col, width=style.VECTOR)
        c.segment(g(x, 0), g(x, x), color="muted", width=style.CTRL, dash="dotted")
        g.point(x, x, color="ink", r=2.0)
        c.text(g(x, 0.05), f"{x:.3f}", pos="above right", size="footnotesize")
    c.text(g(6, 3 * (1 - math.exp(-6))), r"$3(1 - e^{-x})$", pos="below left", size="footnotesize", color="series1")
    c.text(g(1.0, 5.2), r"$5(1 - e^{-x})$", pos="left", size="footnotesize", color="series2")
