"""M1, Chapter 6, fig:small-oscillation-parabola (moving figure small-oscillation-parabola). The well of
ex:cubic-equilibria, U(x) = U0 (s^3 - 3 s) with s = x/(1 m) and U0 = 1.0 J, and the parabola
U(x0) + 1/2 U''(x0) (x - x0)^2 with x0 = 1.0 m, U(x0) = -2.0 J and U''(x0) = 6.0 J/m^2. Two energies: E_a = -1.7 J,
where the turning points of the well and of the parabola nearly agree, and E_b = 1.0 J, where they do not. On the site
the reader sets the amplitude and sees a body move in the well and in the parabola, the second with
omega = sqrt(U''(x0)/m)."""

import math

from _m1_06 import Frame, roots

from phb.figlib import FULL, figure, style

U0 = 1.0


def U(x):
    return U0 * (x ** 3 - 3 * x)


X0 = 1.0
U2 = 6 * U0 * X0
assert abs(U(X0) + 2.0) < 1e-12 and abs(U2 - 6.0) < 1e-12


def P(x):
    return U(X0) + 0.5 * U2 * (x - X0) ** 2


EA, EB = -1.7, 1.0
WA = roots(lambda x: U(x) - EA, -0.99, 2.5)
WB = roots(lambda x: U(x) - EB, -0.99, 2.5)
PA = [X0 - math.sqrt(2 * (EA - U(X0)) / U2), X0 + math.sqrt(2 * (EA - U(X0)) / U2)]
PB = [X0 - math.sqrt(2 * (EB - U(X0)) / U2), X0 + math.sqrt(2 * (EB - U(X0)) / U2)]
assert len(WA) == 2 and len(WB) == 2
# at E_a the turning points agree to 0.03 m; at E_b the well is wider on the left and narrower on the right
assert max(abs(a - b) for a, b in zip(WA, PA)) < 0.03
assert WB[0] < PB[0] - 0.2 and WB[1] < PB[1]

ALT = ("A graph of potential energy in joules against x in metres from minus 2 to 2.5. A black cubic curve rises "
       "from the left to a hump at x = -1 with U = 2 J, falls into a well with its bottom at x = 1 and U = -2 J, and "
       "rises steeply to the right. A coloured parabola touches the bottom of the well. A low energy line E_a just "
       "above the bottom meets the curve and the parabola at nearly the same points. A higher line E_b at 1 J meets "
       "the well much further left and a little less far right than the parabola.")


@figure("m1-06-small-oscillation-parabola", size=(FULL, 3.0), alt=ALT)
def well(c):
    f = Frame(c, (-2.0, 2.6), (-2.6, 3.0), (0, 0, 8.6, 4.6))
    f.axes(xlabel=r"x\ (\mathrm{m})", ylabel=r"U\ (\mathrm{J})", xticks=(-2, -1, 1, 2), yticks=(-2, -1, 1, 2),
           xat=0.0, yat=0.0)
    c.curve([f(x, U(x)) for x in [-2.0 + 4.6 * i / 400 for i in range(401)] if -2.6 <= U(x) <= 3.0], color="ink")
    c.curve([f(x, P(x)) for x in [-0.5 + 3.0 * i / 300 for i in range(301)] if P(x) <= 3.0], color="accent",
            dash="dashed")
    for E, W, Pp, name in ((EA, WA, PA, "E_a"), (EB, WB, PB, "E_b")):
        c.segment(f(-2.0, E), f(2.6, E), color="muted", width=style.CTRL)
        c.label(f(2.6, E), name, pos="right")
        for x in W:
            c.point(f(x, E))
        for x in Pp:
            c.point(f(x, E), color="accent", hollow=True)
    c.point(f(X0, U(X0)), label="x_0", pos="below")
