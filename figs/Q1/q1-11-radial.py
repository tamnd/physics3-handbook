"""Q1, Chapter 11, fig:dbw-radial. The probability density in r of the states 1s, 2p and 3d of hydrogen, the states
with l = n - 1: dP/dr = r^(2n) exp(-2r/(n a_0)) / ((2n)! (n a_0/2)^(2n+1)), in units of 1/a_0, against r/a_0 from 0
to 20. Each peaks at r = n^2 a_0, the radius of Bohr's orbit n (eq:bhr-radius), drawn as a dashed line; the program
checks the normalization and the peaks. Chapter 13 derives the states.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the probability density per unit radius, in units of 1 over a0, from 0 to 0.6, against r over a0 "
       "from 0 to 20. Three smooth humps start at zero. The one labelled 1s peaks at 0.54 at r equals a0, the one "
       "labelled 2p peaks at 0.20 at 4 a0, and the one labelled 3d peaks at 0.11 at 9 a0; each is lower and wider "
       "than the one before. Dashed vertical lines at 1, 4 and 9 are labelled n equals 1, 2 and 3.")


def dens(n, r):
    return r ** (2 * n) * math.exp(-2 * r / n) / (math.factorial(2 * n) * (n / 2) ** (2 * n + 1))


for n in (1, 2, 3):
    total = sum(dens(n, 0.005 * (i + 0.5)) for i in range(20000)) * 0.005
    assert abs(total - 1) < 1e-3, (n, total)
    grid = [0.01 * i for i in range(1, 2001)]
    assert abs(max(grid, key=lambda r: dens(n, r)) - n * n) < 0.011
assert [round(dens(n, n * n), 2) for n in (1, 2, 3)] == [0.54, 0.2, 0.11]


@figure("q1-11-radial", size=(FULL, 2.3), alt=ALT)
def radial(c):
    g = ph.Frame(c, (0, 20), (0, 0.6), box=(0, 0, 5.0, 2.0))
    g.axes(r"r/a_0", r"a_0\,\mathrm{d}P/\mathrm{d}r", None, None, xticks=(0, 4, 8, 12, 16, 20),
           yticks=(0, 0.2, 0.4, 0.6), grid=False)
    for n, name, at, pos in ((1, "1s", 1.7, "right"), (2, "2p", 4, "above right"), (3, "3d", 9, "above right")):
        g.curve(([n * n, n * n], [0, 0.58]), color="muted", width=style.CONSTR, dash="dashed")
        c.text(g(n * n, 0.58), f"$n = {n}$", pos="right", size="footnotesize", gap=2)
        g.curve(lambda r, n=n: dens(n, r), 0, 20, color="accent" if n == 1 else "ink", width=style.VECTOR, n=300,
                dash="solid" if n != 2 else "dashed")
        c.text(g(at, dens(n, at)), name, pos=pos, size="footnotesize", gap=4)
