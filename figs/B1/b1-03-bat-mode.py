"""B1, Chapter 3, fig:bnc-bat-mode, Section 4 (bats and rackets). The first bending mode of a uniform bar with free
ends (Euler-Bernoulli beam): y(x) = cosh(bx) + cos(bx) - s (sinh(bx) + sin(bx)), with bL the first root of
cos(bL) cosh(bL) = 1, bL = 4.7300, and s = (cosh bL - cos bL)/(sinh bL - sin bL). The program finds the root and the
two nodes, at 0.224 L from each end, by bisection. The bend is drawn far larger than it is."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph


def bisect(f, a, b, n=200):
    fa = f(a)
    for _ in range(n):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return (a + b) / 2


BL = bisect(lambda z: math.cos(z) * math.cosh(z) - 1, 4.0, 5.0)
S = (math.cosh(BL) - math.cos(BL)) / (math.sinh(BL) - math.sin(BL))


def shape(x):
    z = BL * x
    return math.cosh(z) + math.cos(z) - S * (math.sinh(z) + math.sin(z))


NODE = bisect(shape, 0.05, 0.4)
assert abs(BL - 4.7300) < 5e-5 and abs(NODE - 0.224) < 5e-4 and abs(shape(1 - NODE)) < 1e-9

LEN, AMP = 5.0, 0.32
XS = np.linspace(0, 1, 201)
Y = np.array([shape(x) for x in XS])
Y = Y / np.max(np.abs(Y))

ALT = ("A straight dashed bar, the bar at rest, and over it a solid curve, the bent bar: its two ends are moved up "
       "and its middle down. The curve crosses the dashed bar at two dots, the nodes, each marked 0.224 L from its "
       "end with a dimension arrow below the bar. A dimension arrow above the bar marks its length L.")


@figure("b1-03-bat-mode", size=(4.7, 1.6), alt=ALT)
def bat_mode(c):
    c.segment((0, 0), (LEN, 0), color="muted", width=1.0, dash="dashed")
    c.curve(list(zip(LEN * XS, AMP * Y)), color="accent")
    for x in (NODE, 1 - NODE):
        c.point((LEN * x, 0), color="accent", r=2.4)
    ph.dimension(c, (0, -0.42), (LEN * NODE, -0.42), r"0.224L")
    ph.dimension(c, (LEN * (1 - NODE), -0.42), (LEN, -0.42), r"0.224L")
    ph.dimension(c, (0, 0.62), (LEN, 0.62), "L")
