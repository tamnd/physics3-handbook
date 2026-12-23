"""F4, Chapter 8, fig:stl-polynomials. Two families of polynomial modes.

(a) The Legendre polynomials P1 to P4 on -1 <= x <= 1: P1 (dotted), P2 (accent), P3 (dashed), P4 (thin), with the
zeros of each as dots on the axis: P3 at 0 and +-0.7746, P4 at +-0.3400 and +-0.8611 (asserted), so the zeros of P3
lie between those of P4. (b) The states H_n(x) exp(-x^2/2) of the quantum oscillator for n = 0 to 3, each scaled to
the largest swing 0.8 and drawn on its level 2n + 1 = lambda_n + 1, inside the well x^2 (thin); each has n zeros
(asserted).
"""

import numpy as np
from numpy.polynomial import hermite as herm
from numpy.polynomial import legendre as leg

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-1, 1, 401)
P = {n: leg.Legendre.basis(n) for n in range(1, 5)}
ZP = {n: np.sort(P[n].roots().real) for n in range(1, 5)}
assert [round(float(z), 4) for z in ZP[3]] == [-0.7746, 0.0, 0.7746]
assert [round(float(z), 4) for z in ZP[4]] == [-0.8611, -0.34, 0.34, 0.8611]
assert all(ZP[4][i] < ZP[3][i] < ZP[4][i + 1] for i in range(3))
assert all(abs(float(P[n](1.0)) - 1) < 1e-12 for n in P)

XH = np.linspace(-3.2, 3.2, 641)


def state(n):
    """H_n(x) exp(-x^2/2), scaled to the largest swing 0.8."""
    y = herm.Hermite.basis(n)(XH) * np.exp(-XH ** 2 / 2)
    return 0.8 * y / np.max(np.abs(y))


for n in range(4):
    s = state(n)
    assert int(np.sum(np.signbit(s[1:]) != np.signbit(s[:-1]))) == n

ALT = ("(a) Four Legendre polynomials on x from minus 1 to 1, all equal to 1 at x = 1: P1, dotted, a straight "
       "line; P2, highlighted, a bowl with its bottom at minus one half; P3, dashed, an S shape; P4, thin, a W shape. "
       "Dots on the axis mark their zeros: 1, 2, 3 and 4 of them, and each zero of P3 lies between two zeros of P4. "
       "(b) A parabola for the well x squared, and inside it four waves drawn on the levels 1, 3, 5 and 7, for n = "
       "0 to 3: a single hump, then waves with 1, 2 and 3 crossings, each fading out beyond the walls of the well.")


@figure("f4-08-polynomials", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def polynomials(a, b):
    f = ph.Frame(a, (-1, 1), (-1, 1), box=(0, 0, 2.2, 1.5))
    f.axes("x", "P_n", "", "", xticks=[-1, 0, 1], yticks=[-1, 0, 1], grid=False, xat=-1)
    a.path([f(-1, 0), f(1, 0)], color="muted", width=style.CTRL)
    styles = {1: ("ink", style.VECTOR, "dotted"), 2: ("accent", style.CURVE, "solid"),
              3: ("ink", style.VECTOR, "dashed"), 4: ("ink", style.CTRL, "solid")}
    for n in (1, 4, 3, 2):
        color, width, dash = styles[n]
        f.curve((X, P[n](X)), color=color, width=width, dash=dash)
    for n in (1, 2, 3, 4):
        for z in ZP[n]:
            f.point(float(z), 0.0, r=1.6)
    spots = {1: (-0.75, "below right"), 2: (-0.55, "below"), 3: (-0.45, "above"), 4: (0.0, "above")}
    for n, (x0, pos) in spots.items():
        a.label(f(x0, float(P[n](x0))), f"P_{n}", pos=pos, size="small", gap=3)
    a.caption = "Legendre"

    g = ph.Frame(b, (-3.2, 3.2), (0, 8.6), box=(0, 0, 2.2, 1.5))
    g.axes("x", "\\lambda_n + 1", "", "", xticks=[-3, 0, 3], yticks=[1, 3, 5, 7], grid=False)
    xw = np.linspace(-2.93, 2.93, 241)
    g.curve((xw, xw ** 2), color="muted", width=style.CTRL)
    for n in range(4):
        lev = 2 * n + 1
        b.path([g(-3.2, lev), g(3.2, lev)], color="light", width=style.GRID)
        g.curve((XH, lev + state(n)), color="accent" if n == 2 else "ink",
                width=style.CURVE if n == 2 else style.VECTOR)
        b.label(g(3.2, lev), f"n = {n}", pos="right", size="small", gap=3)
    b.caption = "Hermite"
