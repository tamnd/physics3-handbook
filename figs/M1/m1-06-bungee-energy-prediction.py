"""M1, Chapter 6, fig:bungee-energy-prediction. A sketch in arbitrary units of the energy balance of the drop in
lab:rubber-band-bungee. The stored energy A(s) is the area under the force curve of fig:bungee-force-curve,
F(s) = 2.2 (1 - exp(-6 s)) + 0.4 s + 2 s^4, so A(s) = 2.2 (s - (1 - exp(-6 s))/6) + 0.2 s^2 + 0.4 s^5. The line is
m g (L0 + s) with m g = 1 and L0 = 0.8. The lowest point s_max is where they meet; the band is A(s) changed by
8 percent each way, and the interval on the s axis is the range of s_max that it gives."""

import math

from _m1_06 import Frame, roots

from phb.figlib import FULL, figure, style, tint

MG, L0, DA = 1.0, 0.8, 0.08


def F(s):
    return 2.2 * (1 - math.exp(-6 * s)) + 0.4 * s + 2.0 * s ** 4


def A(s):
    return 2.2 * (s - (1 - math.exp(-6 * s)) / 6) + 0.2 * s * s + 0.4 * s ** 5


n = 2000
assert abs(sum(F((i + 0.5) / n) for i in range(n)) / n - A(1.0)) < 1e-6


def line(s):
    return MG * (L0 + s)


SMAX = roots(lambda s: A(s) - line(s), 0.2, 1.3)
LO = roots(lambda s: (1 + DA) * A(s) - line(s), 0.2, 1.3)
HI = roots(lambda s: (1 - DA) * A(s) - line(s), 0.2, 1.3)
assert len(SMAX) == len(LO) == len(HI) == 1
SMAX, LO, HI = SMAX[0], LO[0], HI[0]
assert LO < SMAX < HI

ALT = ("A sketch of energy against stretch s, without numbers. A curve A(s) starts at zero and bends upward ever "
       "more steeply; a shaded band around it shows its uncertainty. A straight line, the potential energy lost, "
       "starts above zero and rises slowly. The curve crosses the line at s_max, marked on the s axis together "
       "with a short interval that comes from where the edges of the band cross the line.")


@figure("m1-06-bungee-energy-prediction", size=(FULL * 0.8, 2.6), alt=ALT)
def energy(c):
    f = Frame(c, (0, 1.15), (0, 2.8), (0, 0, 6.4, 3.6))
    f.axes(xlabel="s", ylabel="", xticks=(), yticks=(), grid=False, xat=0, yat=0)
    c.text(f(0, 2.8), "energy", pos="right", size="footnotesize")
    ss = [1.1 * i / 200 for i in range(201)]
    up = [f(s, min((1 + DA) * A(s), 2.8)) for s in ss]
    dn = [f(s, (1 - DA) * A(s)) for s in ss]
    c.region(up + dn[::-1], color="accent", k=0.8)
    c.curve([f(s, A(s)) for s in ss if A(s) <= 2.8], color="accent")
    c.label(f(1.08, A(1.08)), r"A(s)", pos="left")
    c.segment(f(0, line(0)), f(1.15, line(1.15)), color="ink", width=style.CURVE)
    c.label(f(0.2, line(0.2)), r"mg(L_0 + s)", pos="above left")
    c.point(f(SMAX, line(SMAX)))
    c.helper(f(SMAX, line(SMAX)), f(SMAX, 0))
    c.segment(f(LO, 0), f(HI, 0), color="accent", width=2.0)
    c.label(f(SMAX, 0), r"s_\text{max}", pos="below", gap=3)
