"""F3, Chapter 2, fig:ser-error-orders. The errors of the Taylor polynomials of order 1, 3 and 5 of sin(theta).

|sin(theta) - P_n(theta)| for n = 1, 3 and 5, against theta from 0.01 to 1 rad on log-log axes. The error is summed
from the terms left out of the series (30 of them), because sin(theta) - P_5(theta) near 1e-18 is below the rounding
of a direct difference; at theta = 0.1 the two ways agree (asserted). The slopes are 3, 5 and 7 (asserted from the
points at 0.01 and 0.02), and at theta = 0.1 (accent dots) the errors are 1.7e-4, 8.3e-8 and 2.0e-11, as the caption
prints (asserted: 1.67e-4, 8.33e-8 and 1.98e-11).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

ORDERS = (1, 3, 5)


def error(n, t):
    """sin(t) - P_n(t), as the sum of the terms of order n + 2, n + 4, ... (n odd), in absolute value."""
    t = np.asarray(t, float)
    s = sum((-1) ** ((k - 1) // 2) * t ** k / math.factorial(k) for k in range(n + 2, n + 62, 2))
    return np.abs(s)


def poly(n, t):
    return sum((-1) ** ((k - 1) // 2) * t ** k / math.factorial(k) for k in range(1, n + 1, 2))


AT = 0.1
VALS = [float(error(n, AT)) for n in ORDERS]
for n, v in zip(ORDERS, VALS, strict=True):
    assert abs(v - abs(math.sin(AT) - poly(n, AT))) < 1e-5 * v
    assert abs(math.log10(error(n, 0.02) / error(n, 0.01)) / math.log10(2) - (n + 2)) < 0.01
assert [f"{v:.2e}" for v in VALS] == ["1.67e-04", "8.33e-08", "1.98e-11"]
assert [f"{v:.1e}" for v in VALS] == ["1.7e-04", "8.3e-08", "2.0e-11"]
SHOW = ("1.7\\times 10^{-4}", "8.3\\times 10^{-8}", "2.0\\times 10^{-11}")

LT = np.linspace(-2, 0, 201)

ALT = ("A graph on log-log axes of the error of the Taylor polynomials of order 1, 3 and 5 of sin theta, against "
       "theta from 0.01 to 1 radian; the errors run from 10 to the minus 18 up to 1. The three errors are straight "
       "lines that rise to the right, steeper for a higher order: slopes 3, 5 and 7. At theta = 0.1 three dots mark "
       "the values 1.7 times 10 to the minus 4, 8.3 times 10 to the minus 8 and 2.0 times 10 to the minus 11.")


@figure("f3-02-error-orders", size=(4.5, 2.7), alt=ALT)
def orders(c):
    f = ph.Frame(c, (-2, 0), (-18, 0.4), box=(0, 0, 3.8, 2.6))
    f.axes("\\theta", "\\lvert \\sin\\theta - P_n(\\theta) \\rvert", "rad", xticks=[-2, -1, 0],
           xticklabels=["0.01", "0.1", "1"], yticks=[-18, -15, -12, -9, -6, -3, 0],
           yticklabels=["10^{-18}", "10^{-15}", "10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"])
    for k, n in enumerate(ORDERS):
        ly = np.log10(error(n, 10 ** LT))
        f.curve((LT, ly), color="ink", width=style.CURVE)
        c.label(f(0, ly[-1]), f"n = {n}", pos="right", gap=3)
        f.point(-1, math.log10(VALS[k]), color="accent", r=2.2)
        c.label(f(-1, math.log10(VALS[k])), SHOW[k], pos="above left", color="accent", gap=3)
