"""F3, Chapter 2, fig:ser-exp-taylor. e^x and its Taylor polynomials of order 1, 2, 3 and 5.

e^x (solid) for x from -3 to 3, and the polynomials of @eq:ser-exp of order 1, 2, 3 and 5 (thin, in four dash
patterns). At x = 3 the polynomial of order 5 is 18.4 against e^3 = 20.09, 8 percent low (in the accent, asserted).
The text also prints the terms 1, 3, 4.5, 4.5, 3.375 at x = 3, the sum of eight terms 19.85 (1.2 percent low) and
the sum 1.105167 of four terms at x = 0.1 against e^0.1 = 1.105171 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def taylor_exp(x, n: int):
    """The Taylor polynomial of e^x about 0 of order n."""
    x = np.asarray(x, float)
    return sum(x ** k / math.factorial(k) for k in range(n + 1))


E3, P5 = math.exp(3), float(taylor_exp(3.0, 5))
assert round(P5, 6) == 18.4 and round(E3, 2) == 20.09 and round(100 * (1 - P5 / E3)) == 8
assert [3 ** k / math.factorial(k) for k in range(5)] == [1, 3, 4.5, 4.5, 3.375]
P7 = float(taylor_exp(3.0, 7))
assert round(P7, 2) == 19.85 and round(100 * (1 - P7 / E3), 1) == 1.2
assert round(float(taylor_exp(0.1, 3)), 6) == 1.105167 and round(math.exp(0.1), 6) == 1.105171

ORDERS = ((1, "dotted"), (2, "dash dot"), (3, "densely dashed"), (5, "dashed"))

ALT = ("A graph of e to the x for x from minus 3 to 3, a solid curve that is nearly flat at the left and climbs to "
       "20.09 at x = 3. Four dashed polynomials, of order 1, 2, 3 and 5, lie on the curve near x = 0 and fall below "
       "it at the right, the line of order 1 most, ending at 4, 8.5 and 13 for the orders 1, 2 and 3. The polynomial "
       "of order 5 ends at 18.4, marked with a short bar against 20.09: 8 percent low. At the left the polynomials "
       "of odd order dip below zero.")


@figure("f3-02-exp-taylor", size=(4.4, 2.8), alt=ALT)
def exp_taylor(c):
    f = ph.Frame(c, (-3, 3), (-3, 21), box=(0, 0, 6.6, 5.0))
    f.axes("x", "y", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 5, 10, 15, 20])
    xs = np.linspace(-3, 3, 301)
    f.curve((xs, np.exp(xs)), color="ink")
    for n, dash in ORDERS:
        f.curve((xs, taylor_exp(xs, n)), color="ink", width=style.VECTOR, dash=dash)
        if n < 5:
            c.label(f(3, float(taylor_exp(3.0, n))), f"n = {n}", pos="right", gap=3)
    c.segment(f(3, P5), f(3, E3), color="accent", width=2.0)
    f.point(3, E3, r=2.2)
    f.point(3, P5, r=2.2, color="accent")
    c.label(f(3, E3), f"e^3 = {E3:.2f}", pos="right", gap=4)
    c.label(f(3, P5), f"n = 5{{:}}\\ {P5:.1f}", pos="right", color="accent", gap=4)
    c.text(f(3, P5 - 2.0), "8 percent low", pos="right", color="accent", gap=4)
    c.label(f(1.6, math.exp(1.6)), "e^x", pos="above left", gap=3)
