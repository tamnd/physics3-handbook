"""F5, Chapter 9, fig:bvp-box. The levels of the box psi'' = -lambda psi, psi(0) = psi(1) = 0, on a grid.

(a) As Example_box of eigen_test.go (eigenvalue of _f5_09), the ten eigenvalues of the matrix of N = 10 inner
points, h = 1/11 (dots), from 9.803 to 474.197, against (k pi)^2 (open circles), and the dashed line 4/h^2 = 484
that the grid values stay below. (b) log10 |error| of the lowest level against log10 h: the grid for N = 10, 20,
40, 80, 160, 320 (accent dots, as Example_boxError), the leading term pi^4 h^2/12 (dashed), and shooting with RK4 in
5, 10, 20, 40, 80, 160 steps with the secant method (squares, as Example_boxShoot), whose error falls by 16 a
halving, as h^4.
"""

import math

from _f5_09 import eigenvalue, secant, shoot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def grid(n):
    h = 1 / (n + 1)
    return [2 / (h * h)] * n, [-1 / (h * h)] * (n - 1), h


D, E, H = grid(10)
LAM = [eigenvalue(D, E, k) for k in range(10)]
TRUE = [((k + 1) * math.pi) ** 2 for k in range(10)]
assert [f"{v:.3f}" for v in (LAM[0], LAM[9])] == ["9.803", "474.197"] and f"{4 / H / H:.0f}" == "484"
assert all(v < 4 / H / H for v in LAM) and all(v < t for v, t in zip(LAM, TRUE, strict=True))
GRID = []
for n in (10, 20, 40, 80, 160, 320):
    d, e, h = grid(n)
    GRID.append((h, eigenvalue(d, e, 0) - math.pi ** 2))
assert f"{GRID[0][1]:.4e}" == "-6.6904e-02" and f"{GRID[4][1]:.4e}" == "-3.1316e-04"


def end(n):
    return lambda eps: shoot(lambda x, y, yp: -eps * y, 0, 1, 0, 1, n)[0]


RK = []
for n in (5, 10, 20, 40, 80, 160):
    e1, _, _ = secant(end(n), 9, 10, 1e-13, 50)
    RK.append((1 / n, e1 - math.pi ** 2))
assert [f"{e:.2e}" for _, e in RK[1:4]] == ["1.55e-03", "9.93e-05", "6.25e-06"]
assert all(e > 0 for _, e in RK) and all(15 < RK[i][1] / RK[i + 1][1] < 16.5 for i in range(1, 5))


def lg(v):
    return math.log10(abs(v))


ALT = ("Two plots side by side. Left, lambda from 0 to 1000 against k from 1 to 10. Open circles rise along a "
       "parabola from about 10 at k = 1 to about 987 at k = 10. Black dots start on the circles and bend away "
       "below them, to about 474 at k = 10, under a dashed horizontal line at 484. Right, log10 of the absolute "
       "error of the lowest level, from -8 to 0, against h from 0.003 to 0.3 on a logarithmic scale. Accent dots "
       "lie on a dashed straight line of slope 2, from about -1.2 at h = 0.09 to about -4.1 at h = 0.003. Black "
       "squares lie on a steeper line of slope 4, from about -1.7 at h = 0.2 to about -7.6 at h = 0.006.")


def square(c, p):
    x, y = p
    s = 0.04
    c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", width=style.VECTOR)


@figure("f5-09-box", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def box_fig(a, b):
    g = ph.Frame(a, (0.3, 10.7), (0, 1050), box=(0, 0, 2.3, 1.8))
    g.axes("k", "\\lambda", "", "", xticks=list(range(1, 11)), yticks=[0, 250, 500, 750, 1000], grid=False,
           yat=0.3)
    a.segment(g(0.3, 4 / H / H), g(10.7, 4 / H / H), color="muted", width=style.CTRL, dash="dashed")
    for k in range(10):
        g.point(k + 1, TRUE[k], r=1.9, hollow=True)
        g.point(k + 1, LAM[k], r=1.9)
    a.label(g(1.0, 484), "4/h^2", pos="above right", color="mutedtext")
    a.label(g(7.6, TRUE[7]), "(k\\pi)^2", pos="left")
    a.text(g(8.4, 380), "grid", pos="below right")
    a.caption = "the levels for N = 10"
    h = ph.Frame(b, (-2.7, -0.5), (-8.5, 0.3), box=(0, 0, 2.3, 1.8))
    h.axes("h", "\\log_{10}\\lvert\\text{error}\\rvert", "", "", xticks=[-2.5, -2, -1.5, -1, -0.5],
           xticklabels=["", "0.01", "", "0.1", ""], yticks=[-8, -6, -4, -2, 0], grid=False, xat=-8.5, yat=-2.7)
    xs = [-2.7 + i * 0.05 for i in range(41)]
    h.curve((xs, [lg(math.pi ** 4 * (10 ** x) ** 2 / 12) for x in xs]), color="ink", width=style.CTRL,
            dash="dashed")
    for hh, e in GRID:
        h.point(math.log10(hh), lg(e), r=1.9, color="accent")
    for hh, e in RK:
        square(b, h(math.log10(hh), lg(e)))
    b.text(h(-2.2, -2.2), "grid", pos="above left", color="accent")
    b.text(h(-1.3, -5.4), "shooting", pos="below right")
    b.caption = "the error of the lowest level"
