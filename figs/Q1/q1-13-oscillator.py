"""Q1, Chapter 13, fig:sch-oscillator. The four lowest states of an oscillator, U = m omega^2 x^2/2. With u = x/b,
b = sqrt(hbar/(m omega)), and energies in units of hbar omega, U = u^2/2, the levels are n + 1/2 and the states are
H_n(u) exp(-u^2/2) with the Hermite polynomials 1, 2u, 4u^2 - 2 and 8u^3 - 12u. Each wave is drawn on its level with
the height 0.4. The ticks mark the classical turning points u = sqrt(2n + 1), where u^2/2 = n + 1/2. The program
checks that each H_n exp(-u^2/2) solves -psi''/2 + u^2 psi/2 = (n + 1/2) psi, that state n has n nodes, and that
each wave is still not zero past its turning point.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A parabola of the potential energy drawn as a grey curve, against the position x in units of b from minus 4 "
       "to 4. Four horizontal lines inside it mark the levels one half, three halves, five halves and seven halves h "
       "bar omega, at equal steps. On each line sits a wave with 0, 1, 2 and 3 nodes. Each wave runs a little past "
       "the points where its line meets the parabola, which are marked with short ticks.")

HERM = (lambda u: 1.0, lambda u: 2 * u, lambda u: 4 * u * u - 2, lambda u: 8 * u ** 3 - 12 * u)


def psi(n, u):
    return HERM[n](u) * math.exp(-u * u / 2)


for n in range(4):
    for u in (-2.3, -0.7, 0.4, 1.9):
        d = 1e-4
        lap = (psi(n, u + d) - 2 * psi(n, u) + psi(n, u - d)) / d ** 2
        assert abs(-lap / 2 + u * u / 2 * psi(n, u) - (n + 0.5) * psi(n, u)) < 1e-5
    us = [-4 + (i + 0.37) / 500 for i in range(4000)]
    assert sum(1 for a, b in zip(us, us[1:]) if psi(n, a) * psi(n, b) < 0) == n
    assert abs(psi(n, math.sqrt(2 * n + 1) + 0.3)) > 0.01
S = 0.4
TOP = 4.6
XP = math.sqrt(2 * TOP)


@figure("q1-13-oscillator", size=(WIDE, 2.8), alt=ALT)
def oscillator(c):
    g = ph.Frame(c, (-4.3, 4.3), (0, TOP), box=(0, 0, 3.0, 2.3))
    g.axes("x/b", r"E/\hbar\omega", "", "", xticks=(-4, -2, 0, 2, 4), yticks=(0.5, 1.5, 2.5, 3.5),
           yticklabels=("1/2", "3/2", "5/2", "7/2"), grid=False, yat=-4.3)
    g.curve(lambda u: u * u / 2, -XP, XP, color="muted", width=style.CURVE, n=300)
    for n in range(4):
        e = n + 0.5
        top = max(abs(psi(n, -4 + i / 100)) for i in range(801))
        tp = math.sqrt(2 * n + 1)
        c.path([g(-4, e), g(4, e)], color="muted", width=style.CTRL, dash="dashed")
        g.curve(lambda u, n=n, e=e, top=top: e + S * psi(n, u) / top, -4, 4, color="accent", width=style.CURVE,
                n=500)
        for s in (-1, 1):
            c.tick(g(s * tp, e), (0, 1), length=5)
        c.label(g(4, e), rf"n = {n}", pos="right", size="footnotesize", gap=3)
