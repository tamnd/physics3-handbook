"""B1, Chapter 6, fig:cok-biot, Section 4 (the Biot number). A sphere at T0 put into a fluid at Tf, with the flux
h (Tf - Ts) at its surface (eq:cok-surface-flux). With theta = (T - Tf) / (T0 - Tf) and Fo = D t / R^2 the series is
    theta = sum_n C_n exp(-z_n^2 Fo) sin(z_n r / R) / (z_n r / R),  1 - z_n cot z_n = Bi,
    C_n = 4 (sin z_n - z_n cos z_n) / (2 z_n - sin 2 z_n)
(Bergman et al. 2011, Section 5.6). The roots are found by bisection. The dotted line is the lumped model,
theta = exp(-3 Bi Fo), from eq:cok-lumped-tau with m / A = rho R / 3. The asserts check the values in the text of the
chapter: z_1 = 0.5423 for Bi = 0.1 and 2.836 for Bi = 10."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph


def roots(bi, n=60):
    out = []
    for j in range(n):
        lo, hi = j * math.pi + 1e-9, (j + 1) * math.pi - 1e-9
        f = lambda z: 1 - z / math.tan(z) - bi
        if f(lo) * f(hi) > 0:
            continue
        for _ in range(80):
            mid = (lo + hi) / 2
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        out.append((lo + hi) / 2)
    return out


def theta(z, rf, fo):
    tot = 0.0
    for zn in z:
        cn = 4 * (math.sin(zn) - zn * math.cos(zn)) / (2 * zn - math.sin(2 * zn))
        g = 1.0 if rf == 0 else math.sin(zn * rf) / (zn * rf)
        tot += cn * math.exp(-zn * zn * fo) * g
    return tot


Z01, Z10 = roots(0.1), roots(10.0)
assert round(Z01[0], 4) == 0.5423 and round(Z10[0], 3) == 2.836
assert (round(theta(Z01, 0, 1.0), 3), round(theta(Z01, 1, 1.0), 3), round(math.exp(-0.3), 3)) == (0.767, 0.730, 0.741)
assert (round(theta(Z10, 0, 0.1), 3), round(theta(Z10, 1, 0.1), 3)) == (0.796, 0.098)

ALT = ("Two graphs of theta, from 0 to 1, the part of the step still to come. (a) Biot number 0.1, against D t over R "
       "squared from 0 to 10: a solid curve for the centre, a dashed curve for the surface and a dotted curve for "
       "Newton's law all fall together from 1 to about 0.05; the surface starts a little lower. (b) Biot number 10, "
       "against D t over R squared from 0 to 0.5: the dashed surface curve drops steeply to 0.1 at 0.1 and on to 0, "
       "while the solid centre curve stays at 1 until about 0.03 and then falls in an S shape, to about 0.03 at 0.5.")


@figure("b1-06-biot", size=(5.3, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def biot(a, b):
    for c, z, x1, xt, bi, cap in ((a, Z01, 10.0, [0, 2, 4, 6, 8, 10], 0.1, r"$\mathrm{Bi} = 0.1$"),
                                  (b, Z10, 0.5, [0, 0.1, 0.2, 0.3, 0.4, 0.5], 10.0, r"$\mathrm{Bi} = 10$")):
        ph.plot_frame(c, 0, x1, 0, 1, x=r"Dt/R^2", y=r"\theta", xticks=xt, yticks=[0, 0.5, 1])
        fos = [x1 * k / 200 for k in range(201)]
        c.curve([(fo, min(1.0, theta(z, 0, fo))) for fo in fos[1:]], color="series1")
        c.curve([(0.0, 1.0)] + [(fo, theta(z, 1, fo)) for fo in fos[1:]], color="series2", dash="dashed")
        if bi < 1:
            c.curve([(fo, math.exp(-3 * bi * fo)) for fo in fos], color="ink", width=0.6, dash="dotted")
        c.caption = cap
    a.text((5.0, theta(Z01, 0, 5.0)), "centre", pos="above right", color="series1")
    a.segment((1.5, theta(Z01, 1, 1.5)), (2.4, 0.2), color="muted", width=0.4)
    a.text((2.4, 0.2), "surface", pos="below", color="series2")
    a.label((7.5, math.exp(-2.25)), r"\text{Newton}", pos="above right", size="footnotesize")
    b.text((0.16, theta(Z10, 0, 0.16)), "centre", pos="right", color="series1")
    b.text((0.12, 0.08), "surface", pos="above right", color="series2")
