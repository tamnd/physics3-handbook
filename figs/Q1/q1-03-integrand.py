"""Q1, Chapter 3, fig:bbr-integrand. The integrand x^3/(e^x - 1) of the total radiance, with the area under it,
pi^4/15 = 6.494, and its peak at x = 2.821, the peak of B_nu.

The program checks the numbers of the caption and the alt text: the area by a sum (6.4939), the peak 2.8214 and its
height 1.421, and that the part of the area beyond x = 12 is below 0.02.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def f(x: float) -> float:
    return 0.0 if x == 0 else x ** 3 / math.expm1(x)


N = 200000
AREA = sum(f((i + 0.5) * 40 / N) for i in range(N)) * 40 / N
assert abs(AREA - math.pi ** 4 / 15) < 1e-6 and f"{AREA:.4f}" == "6.4939"
X3 = 3.0
for _ in range(50):
    X3 = 3 * (1 - math.exp(-X3))
assert f"{X3:.4f}" == "2.8214" and f"{f(X3):.3f}" == "1.421"
assert sum(f(12 + (i + 0.5) * 28 / N) for i in range(N)) * 28 / N < 0.02

ALT = ("A plot of x cubed over e to the x minus 1, from 0 to 1.6, against x from 0 to 12. The curve starts at 0, "
       "rises to a top of 1.42 at x = 2.82, marked by a dot and a vertical dotted line, and falls toward 0 by x = 12. "
       "The area under the curve is shaded and labelled pi to the 4 over 15 = 6.494.")


@figure("q1-03-integrand", size=(WIDE, 2.4), alt=ALT)
def integrand(c):
    g = ph.Frame(c, (0, 12), (0, 1.6), box=(0, 0, 6.0, 3.2))
    g.axes("x", r"x^3/(e^x - 1)", "", "", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 0.5, 1, 1.5])
    xs = [12 * i / 240 for i in range(241)]
    c.region([g(0, 0)] + [g(x, f(x)) for x in xs] + [g(12, 0)], color="series1", k=0.75)
    g.curve(f, 0, 12, color="series1", width=style.VECTOR)
    c.segment(g(X3, 0), g(X3, f(X3)), color="muted", width=style.CTRL, dash="dotted")
    g.point(X3, f(X3), color="ink", r=2.0)
    c.text(g(X3, f(X3)), "2.821", pos="above right", size="footnotesize")
    c.text(g(6.0, 0.9), r"area $\pi^4/15 = 6.494$", pos="right", size="footnotesize")
