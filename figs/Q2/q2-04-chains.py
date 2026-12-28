"""Q2, Chapter 4, fig:qho-chains. The two chains of coefficients of eq:qho-recursion for the energy 5/2: the factors
that lead from a_j to a_(j+2).
"""

import math
import os
import sys
from fractions import Fraction

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import shot  # noqa: E402

def factor(j, eps=Fraction(5, 2)):
    return (2 * j + 1 - 2 * eps) / ((j + 2) * (j + 1))


assert [str(factor(j)) for j in (0, 2, 1, 3, 5)] == ["-2", "0", "-1/3", "1/10", "1/7"]
assert abs(shot(2.5, 1.0) + math.exp(-0.5)) < 1e-12
ROWS = [(1.35, 0, [("-2", None), ("0", None), (None, None)]),
        (0.0, 1, [(r"-\tfrac{1}{3}", None), (r"\tfrac{1}{10}", None), (r"\tfrac{1}{7}", None)])]
ALT = ("Two rows of circles joined by arrows. Upper row: a 0, an arrow with the factor minus 2 to a 2, an arrow "
       "with the factor 0 to the place of a 4. There stands a grey 0 in a dashed circle, and another one after it. "
       "Lower row: a 1, minus one third to a 3, one tenth to a 5, one seventh to a 7, and an arrow that goes on.")


@figure("q2-04-chains", size=(WIDE, 1.7), alt=ALT)
def chains(c):
    r, gap = 0.36, 2.2
    for y, start, steps in ROWS:
        dead = False
        for i in range(4):
            x = i * gap
            j = start + 2 * i
            dead = dead or (i > 0 and factor(j - 2) == 0)
            col = "muted" if dead else "ink"
            c.circle((x, y), r, color=col, width=style.CTRL if dead else style.VECTOR,
                     **({"dash": "dashed"} if dead else {}))
            c.label((x, y), "0" if dead else f"a_{{{j}}}", pos="center", color=col)
            name = steps[i][0] if i < 3 else None
            if not (dead and name is None):
                c.arrow((x + r + 0.08, y), (x + gap - r - 0.08, y), color="accent" if name else "ink",
                        width=style.VECTOR)
            if name:
                c.label((x + gap / 2, y), rf"\times{{{name}}}" if name[0] != "-" else rf"\times({name})",
                        pos="above", size="footnotesize")
