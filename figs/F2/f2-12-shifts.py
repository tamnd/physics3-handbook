"""F2, Chapter 12, fig:sys-shifts. The shifts of eight constants between successive CODATA adjustments.

For each of h, e, G, N_A, 1/alpha, m_e, R_inf and k and each pair of successive adjustments from 1973 to 2022
[data/F2/codata-history], z = (new - old)/u_old, where u_old is the standard uncertainty of the older value. The pairs
in which the older value is exact are left out, which leaves 60 shifts. The histogram has cells of width 1; the curve
is 60 times the standard normal density, what the shifts would follow if every u_old were right and each new value
much more accurate than the old.
"""

import math

import numpy as np

from _f2_12 import CD_NZ, CD_SHIFTS, CD_Z

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EDGES = np.arange(-7, 6)
COUNTS = [int(np.sum((CD_Z >= a) & (CD_Z < a + 1))) for a in EDGES[:-1]]
assert COUNTS == [1, 1, 0, 1, 2, 9, 13, 14, 15, 2, 0, 2]
assert sum(COUNTS) == CD_NZ == 60 and CD_Z.min() > -7 and CD_Z.max() < 5
TOP = 25
assert max(COUNTS) < TOP and CD_NZ / math.sqrt(2 * math.pi) < TOP
BIG = sorted(CD_SHIFTS, key=lambda t: t[3])
assert (BIG[0][0], BIG[0][1], BIG[1][0], BIG[1][1]) == ("alpha_inv", 2006, "R_inf", 2014)
assert [t[0] for t in BIG[-2:]] == ["alpha_inv", "m_e"] or [t[0] for t in BIG[-2:]] == ["m_e", "alpha_inv"]

ALT = ("A histogram of 60 shifts z, in units of the older standard uncertainty, from minus 7 to plus 5, in cells of "
       "width 1, with counts from 0 to 25. A bell curve of a normal law is drawn over it, with its top near 24 at zero. "
       "The two cells next to zero hold 13 and 14 shifts, below the curve; the cells from minus 2 to minus 1 and from "
       "plus 1 to plus 2 hold 9 and 15, above it. Five shifts lie beyond 3 in size, where the curve is near zero: one "
       "in each of the cells starting at minus 7, minus 6 and minus 4, and two in the cell from plus 4 to plus 5. "
       "Labels name the shift of 1/alpha from 2006 to 2010 at minus 6.4 and that of R_inf from 2014 to 2018 at minus "
       "5.4.")


@figure("f2-12-shifts", size=(FULL, 2.5), aspect="auto", alt=ALT)
def shifts(c):
    f = ph.Frame(c, (-7, 5), (0, TOP), box=(0, 0, 4.4, 1.9))
    f.axes("z", r"\text{count}", "", "", xticks=tuple(range(-7, 6)), yticks=(0, 5, 10, 15, 20, 25), grid=False,
           over=0.1)
    for a, n in zip(EDGES[:-1], COUNTS):
        if n:
            c.region([f(a + 0.05, 0), f(a + 0.95, 0), f(a + 0.95, n), f(a + 0.05, n)], color="accent", k=0.6,
                     edge="accent")
    zs = np.linspace(-7, 5, 241)
    c.curve([f(float(z), CD_NZ * math.exp(-z * z / 2) / math.sqrt(2 * math.pi)) for z in zs], color="ink",
            width=style.VECTOR)
    for x, y, text in ((-6.5, 12.0, r"\alpha^{-1}\ 2006 \to 2010"), (-5.5, 6.0, r"R_\infty\ 2014 \to 2018")):
        c.segment(f(x, 1.3), f(x, y), color="muted", width=style.CTRL)
        c.label(f(x, y), text, pos="right", gap=2)
