"""Q1, Chapter 12, fig:wpk-spreading. A free Gaussian packet that starts at rest (k0 = 0) with the width sigma0,
drawn at t = 0, tau, 2 tau, 3 tau and 4 tau, eq:wpk-spreading: the density sigma0 |psi|^2 = exp(-u^2/(2 s^2))/
(sqrt(2 pi) s) against u = x/sigma0, with s = sqrt(1 + n^2). The program checks the area of each curve, the ratio
sqrt(10) = 3.16 at 3 tau and that the curve at 4 tau still stands above 0.01 at u = 8.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the probability density against the position in units of the starting width, from minus 10 to 10. "
       "Five bell-shaped curves are centred at 0: a tall narrow one labelled 0, then lower and wider ones labelled "
       "tau, 2 tau, 3 tau and 4 tau. The last is low and wide, reaching past 8 on each side.")

NS = (0, 1, 2, 3, 4)
NAMES = ("0", r"\tau", r"2\tau", r"3\tau", r"4\tau")
COLS = ("accent", "ink", "ink", "ink", "ink")


def width(n):
    return math.sqrt(1 + n * n)


def dens(u, n):
    s = width(n)
    return math.exp(-u * u / (2 * s * s)) / (math.sqrt(2 * math.pi) * s)


for n in NS:
    area = sum(dens(-40 + i * 80 / 8000, n) for i in range(8001)) * 80 / 8000
    assert abs(area - 1) < 1e-6
assert round(width(3), 2) == 3.16 and dens(8, 4) > 0.01


@figure("q1-12-spreading", size=(FULL, 3.0), alt=ALT)
def spreading(c):
    g = ph.Frame(c, (-10, 10), (0, 0.42), box=(0, 0, 4.6, 2.65))
    g.axes(r"x/\sigma_0", r"\sigma_0|\psi|^2", None, None, xticks=(-10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10),
           yticks=(0, 0.1, 0.2, 0.3, 0.4), grid=False)
    for n, name, col in zip(NS, NAMES, COLS, strict=True):
        g.curve(lambda u, n=n: dens(u, n), -10, 10, color=col, width=style.CURVE if n == 0 else style.VECTOR,
                n=800)
        if n == NS[-1]:
            c.label(g(0, dens(0, n)), name, pos="below", size="footnotesize", gap=2.5)
        else:
            c.label(g(0.15, dens(0, n)), name, pos="above right", size="footnotesize", gap=1.5)
