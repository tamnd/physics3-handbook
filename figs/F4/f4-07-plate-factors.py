"""F4, Chapter 7, fig:sep-plate-factors. The two factors of @eq:sep-plate on the square plate, a = b = 20 cm.

(a) Along the hot edge, u against x from 0 to 20 cm: the step of 50 K (dashed) and the sums of the first 1, 2 and 10
odd sine modes 4 u0/(n pi) sin(n pi x/a); the sum of 10 (accent) overshoots to 59.0 K near the corners (asserted;
the odd extension jumps by 100 K there). (b) Into the plate, the factors sinh(n pi (a - y)/a)/sinh(n pi) for n = 1
(accent), 3 and 5 on a log scale against y from 0 to 20 cm, nearly the lines e^(-n pi y/a); at y = a/(n pi) each
is within 1.5 % of 1/e (asserted).
"""

import math

import numpy as np
from _f4_07b import A_PL, U0_PL

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, A_PL, 801)
XC = 100 * X


def partial(count):
    return sum(4 * U0_PL / (n * math.pi) * np.sin(n * math.pi * X / A_PL) for n in range(1, 2 * count, 2))


SUMS = {c: partial(c) for c in (1, 2, 10)}
assert round(float(SUMS[10].max()), 1) == 59.0


def factor(n, y):
    return np.sinh(n * math.pi * (A_PL - y) / A_PL) / math.sinh(n * math.pi)


LO = math.log(0.001)
for _n in (1, 3, 5):
    assert abs(float(factor(_n, A_PL / (_n * math.pi))) * math.e - 1) < 0.015

ALT = ("(a) The value along the hot edge against the position from 0 to 20 centimetres. A dashed step stands at 50 "
       "kelvin across the whole edge. One sine arch peaks near 64; the sum of two modes has two humps; the sum of "
       "ten (highlighted) follows the step closely with small ripples and a peak near 59 close to each corner. "
       "(b) Three falling lines on a logarithmic scale against the distance into the plate from 0 to 20 centimetres, "
       "all starting at 1 at the hot edge. The first (highlighted) falls slowest and bends down to 0 at the far "
       "edge; the third falls three times as steeply and the fifth five times, below 0.001 by 9 centimetres.")


@figure("f4-07-plate-factors", size=(FULL, 1.95), panels=2, share=False, alt=ALT)
def factors(a, b):
    f = ph.Frame(a, (0, 20), (-5, 70), box=(0, 0, 2.0, 1.45))
    f.axes("x", "u", "cm", "K", xticks=[0, 5, 10, 15, 20], yticks=[0, 20, 40, 60], grid=False)
    a.path([f(0, 0), f(0, 50), f(20, 50), f(20, 0)], color="ink", width=style.VECTOR, dash="dashed")
    for c in (1, 2, 10):
        f.curve((XC, SUMS[c]), color="accent" if c == 10 else "ink",
                width=style.CURVE if c == 10 else style.VECTOR)
    a.label(f(10, float(SUMS[1][400])), "1", pos="above", size="small", gap=2)
    a.label(f(5, float(SUMS[2][200])), "2", pos="above", size="small", gap=2)
    a.label(f(10, 50), "10", pos="below", size="small", color="accent", gap=9)
    a.caption = "along the hot edge"

    g = ph.Frame(b, (0, 20), (LO, 0.25), box=(0, 0, 2.0, 1.45))
    g.axes("y", "", "cm", "", xticks=[0, 5, 10, 15, 20], yticks=[math.log(v) for v in (0.001, 0.01, 0.1, 1)],
           yticklabels=["0.001", "0.01", "0.1", "1"], grid=False)
    Y = np.linspace(0, A_PL, 801)[:-1]
    for n in (1, 3, 5):
        fy = factor(n, Y)
        keep = fy > 0.001
        g.curve((100 * Y[keep], np.log(fy[keep])), color="accent" if n == 1 else "ink",
                width=style.CURVE if n == 1 else style.VECTOR)
    for n, yy, pos in ((1, 12.0, "above right"), (3, 10.0, "above right"), (5, 5.0, "below left")):
        b.label(g(yy, math.log(float(factor(n, yy / 100)))), f"n = {n}", pos=pos, size="small",
                color="accent" if n == 1 else "ink", gap=2)
    b.caption = "into the plate"
