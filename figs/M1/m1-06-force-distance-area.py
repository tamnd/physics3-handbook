"""M1, Chapter 6, fig:force-distance-area. (a) The work of a force that changes along x is the area under F_x(x): the
strips F_x dx of the sum. (b) The force of a hand that stretches a spring of k = 200 N/m from 0.10 m to 0.30 m: the
area of the trapezoid is 8.0 J (ex:spring-work)."""

import math

from _m1_06 import Frame

from phb.figlib import FULL, figure, style, tint

K = 200.0
X1, X2 = 0.10, 0.30
W = 0.5 * K * (X2 ** 2 - X1 ** 2)
assert abs(W - 8.0) < 1e-12


def F(x):
    return 2.0 + 1.6 * math.sin(1.1 * x - 0.6) + 0.25 * x


ALT = ("Left: a curve of force against position, with thin vertical strips under it from x_A to x_B; the strips fill "
       "the area under the curve. Right: a straight line of force against stretch for a spring, from 0 to 70 newtons "
       "over 0 to 0.35 metres, with the trapezoid between 0.10 and 0.30 metres shaded; its area is 8.0 joules.")


@figure("m1-06-force-distance-area", size=(FULL, 2.2), alt=ALT)
def areas(c):
    f = Frame(c, (0, 6), (0, 4.5), (0, 0, 4.6, 3.4))
    f.axes(xlabel="x", ylabel=r"F_x", xticks=(), yticks=(), grid=False)
    xa, xb, n = 1.0, 5.0, 16
    for i in range(n):
        x = xa + (xb - xa) * i / n
        dx = (xb - xa) / n
        y = F(x + dx / 2)
        c.polygon([f(x, 0), f(x + dx, 0), f(x + dx, y), f(x, y)], fill=tint("accent", 0.8), color="accent",
                  width=style.CONSTR)
    c.curve(f.fn(F, 0.3, 5.7))
    for x, lab in ((xa, "x_A"), (xb, "x_B")):
        c.tick(f(x, 0), (0, 1))
        c.label(f(x, 0), lab, pos="below", gap=3)
    c.label(f(3.0, 1.0), r"W", pos="center")
    c.text((-1.1, 3.9), "(a)", pos="right")
    g = Frame(c, (0, 0.36), (0, 75), (7.0, 0, 11.6, 3.4))
    g.axes(xlabel=r"x\ (\mathrm{m})", ylabel=r"kx\ (\mathrm{N})", xticks=[0.1, 0.2, 0.3], yticks=[20, 40, 60],
           grid=True)
    c.region([g(X1, 0), g(X2, 0), g(X2, K * X2), g(X1, K * X1)], color="accent", k=0.7)
    c.curve([g(0, 0), g(0.35, K * 0.35)])
    c.label(g(0.2, 18), r"8.0\ \mathrm{J}", pos="center")
    c.text((5.9, 3.9), "(b)", pos="right")
