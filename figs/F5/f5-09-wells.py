"""F5, Chapter 9, fig:bvp-wells. The harmonic and the quartic well in their own units.

(a) As Example_harmonicGrid of wells_test.go (hamiltonian and eigenvalue of _f5_09): log10 of the error of the ground
level of -psi'' + x^2 psi = eps psi, on grids from -6 to 6, against log10 h for h = 0.2, 0.1, 0.05, 0.025 and
0.0125 (accent dots), on the line h^2/16 (dashed), and Richardson's step (4 eps(h/2) - eps(h))/3 from h and h/2,
plotted at h (squares). (b) As Example_quartic: the well x^4 (black) with its four lowest levels on the grid with
h = 0.01 from -5 to 5, 1.0603503, 3.7995882, 7.4554110 and 11.6440720 (dashed, between the turning points), each
wave function from vector drawn about its level, scaled to 0.8 at its largest part (accent), and the levels 1, 3,
5 and 7 of the harmonic well as short dashed marks on the right.
"""

import math

from _f5_09 import eigenvalue, hamiltonian, vector

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def eps(h, k=0):
    d, e, _ = hamiltonian(lambda x: x * x, 1, -6, 6, round(12 / h) - 1)
    return eigenvalue(d, e, k)


HS = [0.2, 0.1, 0.05, 0.025, 0.0125]
EPS = {h: eps(h) for h in HS}
assert (f"{EPS[0.1]:.9f}", f"{EPS[0.05]:.9f}") == ("0.999374609", "0.999843726")
RICH = [(h, (4 * EPS[h / 2] - EPS[h]) / 3 - 1) for h in HS[:-1]]
assert f"{RICH[1][1] + 1:.9f}" == "1.000000098"
assert all(abs((EPS[h] - 1) / (-h * h / 16) - 1) < 0.01 for h in HS[1:])

D, E, H = hamiltonian(lambda x: x ** 4, 1, -5, 5, 999)
Q = [eigenvalue(D, E, k) for k in range(4)]
assert [f"{v:.7f}" for v in Q] == ["1.0603503", "3.7995882", "7.4554110", "11.6440720"]
X = [-5 + (i + 1) * H for i in range(999)]
SHOW = [i for i in range(999) if abs(X[i]) <= 2.1]
WAVES = []
for lam in Q:
    u = vector(D, E, lam)
    top = max(abs(v) for v in u)
    WAVES.append((lam, [lam + 0.8 * u[i] / top for i in SHOW]))


def lg(v):
    return math.log10(abs(v))


ALT = ("Two plots side by side. Left, log10 of the absolute error of the ground level of the harmonic well, from -10 "
       "to -2, against h from 0.01 to 0.2 on a logarithmic scale. Accent dots lie on a dashed straight line of slope "
       "2, from about -2.4 at h = 0.2 to about -5.0 at h = 0.0125. Black squares lie far below, from about -5 at "
       "h = 0.2 to about -9 at h = 0.025, falling faster. Right, the energy from 0 to 13 against x from -2.2 to 2.2. "
       "A black curve x to the fourth rises steeply on both sides. Four dashed horizontal lines between the walls "
       "mark the levels near 1.06, 3.80, 7.46 and 11.64, each with an accent wave that has 0, 1, 2 and 3 nodes. On "
       "the right short dashed marks show the levels 1, 3, 5 and 7 of the harmonic well.")


def square(c, p):
    x, y = p
    s = 0.04
    c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", width=style.VECTOR)


@figure("f5-09-wells", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def wells_fig(a, b):
    g = ph.Frame(a, (-2.1, -0.5), (-10.5, -1.5), box=(0, 0, 2.3, 1.8))
    g.axes("h", "\\log_{10}\\lvert\\text{error}\\rvert", "", "", xticks=[-2, -1.5, -1, -0.5],
           xticklabels=["0.01", "", "0.1", ""], yticks=[-10, -8, -6, -4, -2], grid=False, xat=-10.5, yat=-2.1)
    xs = [-2.1 + i * 0.05 for i in range(33)]
    g.curve((xs, [lg((10 ** x) ** 2 / 16) for x in xs]), color="ink", width=style.CTRL, dash="dashed")
    for h in HS:
        g.point(math.log10(h), lg(EPS[h] - 1), r=1.9, color="accent")
    for h, r in RICH:
        square(a, g(math.log10(h), lg(r)))
    a.label(g(-1.0, lg(0.01 / 16)), "h^2/16", pos="above left")
    a.text(g(-1.3, -8.0), "Richardson", pos="below right")
    a.caption = "the harmonic well: the error"
    q = ph.Frame(b, (-2.3, 2.9), (0, 13.5), box=(0, 0, 2.3, 1.8))
    q.axes("x", "\\varepsilon", "", "", xticks=[-2, -1, 0, 1, 2], yticks=[0, 4, 8, 12], grid=False, yat=-2.3)
    q.curve(lambda x: x ** 4, -1.9, 1.9, color="ink", width=style.CURVE)
    for lam, w in WAVES:
        t = lam ** 0.25
        b.segment(q(-t, lam), q(t, lam), color="muted", width=style.CTRL, dash="dashed")
        q.curve(([X[i] for i in SHOW], w), color="accent", width=style.CTRL)
    for v in (1, 3, 5, 7):
        b.segment(q(2.35, v), q(2.75, v), color="ink", width=style.CTRL, dash="dashed")
    b.label(q(2.55, 7), "x^2", pos="above")
    b.label(q(1.92, 13.2), "x^4", pos="right")
    b.caption = "the quartic well: the levels"
