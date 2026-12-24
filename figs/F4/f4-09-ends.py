"""F4, Chapter 9, fig:lgd-ends. The solutions of the angle equation finite at the north pole, for nu = 1.8, 2, 2.2.

The equation ((1 - x^2) T')' + nu (nu + 1) T = 0 with T(1) = 1. For x >= 0 the solution is the series in u = (1 - x)/2,
F(-nu, nu + 1; 1; u) = sum of (-nu)_k (nu + 1)_k / (k!)^2 u^k, to 80 terms (u <= 1/2). For x < 0 it is integrated by
RK4 in t = ln(1 + x), with T' = Z/(2 - e^t) and Z' = -nu (nu + 1) e^t T, where Z = (1 - x^2) dT/dx; the start at x = 0
is the series and its derivative, Z(0) = -(1/2) dF/du. The step in t is 0.002, down to 1 + x = 1e-6; every fifth
step is kept for the plot. Asserted: nu = 2
gives P2 to 1e-9; at x = 0 the values are -0.495 and -0.4581, and at x = -0.9999 they are 2.1308 and -0.4539; near
the pole each changes by sin(nu pi)/pi times ln 10 = 0.431 for each factor 10 in 1 + x, within 0.002.
(a) The whole range, x from -1 to 1, the y range -1 to 2.5 (the curves stop at its edge). (b) 1 + x from 1e-6 to 1 on
a log scale; the curves are almost straight there. The labels sit at 1 + x = 1e-5 (nu = 1.8, 2) and
3e-4 (nu = 2.2, below its line, clear of the axis).
"""

import math

import numpy as np
from _f4_09 import legendre

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NUS = (1.8, 2.0, 2.2)
DT, TMIN = 0.002, math.log(1e-6)


def series(nu, u, n=80):
    """F and dF/du of F(-nu, nu + 1; 1; u)."""
    c, f, df = 1.0, 0.0, 0.0
    for k in range(n):
        f += c * u ** k
        if k:
            df += k * c * u ** (k - 1)
        c *= (k - nu) * (k + nu + 1) / (k + 1) ** 2
    return f, df


def solve(nu):
    """Points (x, T) on [-1 + 1e-6, 1], x increasing."""
    lam = nu * (nu + 1)
    xs = np.linspace(0.0, 1.0, 201)
    right = [series(nu, (1 - x) / 2)[0] for x in xs]
    f0, df0 = series(nu, 0.5)
    y = np.array([f0, -0.5 * df0])

    def rhs(t, y):
        return np.array([y[1] / (2 - math.exp(t)), -lam * math.exp(t) * y[0]])

    t, left, i = 0.0, [], 0
    while t > TMIN + 1e-12:
        h = -DT
        k1 = rhs(t, y)
        k2 = rhs(t + h / 2, y + h / 2 * k1)
        k3 = rhs(t + h / 2, y + h / 2 * k2)
        k4 = rhs(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        i += 1
        if i % 5 == 0:
            left.append((math.exp(t) - 1, y[0]))
    left.reverse()
    x = np.array([p[0] for p in left] + list(xs))
    v = np.array([p[1] for p in left] + right)
    return x, v


SOL = {nu: solve(nu) for nu in NUS}


def at(nu, x0):
    x, v = SOL[nu]
    return float(np.interp(x0, x, v))


x2, v2 = SOL[2.0]
assert np.max(np.abs(v2 - legendre(2, x2))) < 1e-9
assert round(at(1.8, 0.0), 3) == -0.495 and round(at(2.2, 0.0), 4) == -0.4581
assert round(at(1.8, -0.9999), 4) == 2.1308 and round(at(2.2, -0.9999), 4) == -0.4539
for nu in (1.8, 2.2):
    step = at(nu, -1 + 1e-6) - at(nu, -1 + 1e-5)
    assert abs(step + math.sin(nu * math.pi) / math.pi * math.log(10)) < 0.002

YLO, YHI = -1.0, 2.5

ALT = ("Two plots of the solutions of the Legendre equation that equal 1 at the north pole x = 1. (a) Against x from "
       "-1 to 1: the highlighted curve for nu = 2 is the parabola P2, from 1 at x = 1 down to -0.5 at x = 0 and back "
       "to 1 at x = -1. The dashed curves for nu = 1.8 and nu = 2.2 start with it at x = 1 and drift apart from it "
       "toward x = -1, where the first shoots up and the second shoots down, both off the plot. (b) The same three "
       "near the south pole, against 1 + x on a log scale from one millionth to 1: P2 stays at 1, while the other two "
       "run along straight lines, one up to about 3 and the other down to about -1.3.")


@figure("f4-09-ends", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def ends(a, b):
    f = ph.Frame(a, (-1.1, 1), (YLO, YHI), box=(0, 0, 2.0, 1.6))
    f.axes("x", "\\Theta", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, 0, 1, 2], grid=False)
    a.path([f(-1.1, 0), f(1, 0)], color="light", width=style.GRID)
    for nu in NUS:
        x, v = SOL[nu]
        keep = (v >= YLO) & (v <= YHI)
        acc = nu == 2.0
        f.curve((x[keep], v[keep]), color="accent" if acc else "ink", width=style.CURVE if acc else style.VECTOR,
                dash="solid" if acc else "dashed")
    a.caption = "the whole range"

    g = ph.Frame(b, (-6, 0), (-1.5, 3.2), box=(0, 0, 2.0, 1.6))
    g.axes("1 + x", "\\Theta", xticks=[-6, -4, -2, 0], yticks=[-1, 0, 1, 2, 3],
           xticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False)
    b.path([g(-6, 0), g(0, 0)], color="light", width=style.GRID)
    for nu, lx, pos in zip(NUS, (-5.0, -5.0, -3.5), ("above right", "above right", "below right")):
        x, v = SOL[nu]
        keep = x <= 0
        acc = nu == 2.0
        g.curve((np.log10(1 + x[keep]), v[keep]), color="accent" if acc else "ink",
                width=style.CURVE if acc else style.VECTOR, dash="solid" if acc else "dashed")
        b.label(g(lx, at(nu, -1 + 10 ** lx)), f"\\nu = {nu:g}", pos=pos, size="small", gap=3, halo=True)
    b.caption = "near the south pole"
