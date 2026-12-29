"""Q2, Chapter 9, fig:spn-pauli. The three Pauli matrices and their states as hands.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import SIGMA, STATES, clock  # noqa: E402

ALT = ("Three tables of two times two squares, with a hand in two squares of each. Sigma x has hands to the right in the "
       "upper right and the lower left square. Sigma y has a hand down in the upper right and a hand up in the lower left. "
       "Sigma z has a hand to the right in the upper left and a hand to the left in the lower right. Below each table "
       "stand two pairs of clocks, marked plus 1 and minus 1: the states along that axis and against it.")


@figure("q2-09-pauli", size=(FULL, 3.5), alt=ALT)
def pauli(c):
    d = 1.25
    for i, axis in enumerate("xyz"):
        x = 4.3 * i
        c.label((x + d, 2 * d), rf"\hat{{\sigma}}_{axis}", pos="above", gap=4)
        for r in range(2):
            for k in range(2):
                p = (x + k * d, (1 - r) * d)
                c.region([p, (p[0] + d, p[1]), (p[0] + d, p[1] + d), (p[0], p[1] + d)], color="muted", k=0.9, edge="ink")
                z = complex(SIGMA[axis][r][k])
                if z:
                    m = (p[0] + d / 2 - 0.42 * z.real, p[1] + d / 2 - 0.42 * z.imag)
                    c.arrow(m, (m[0] + 0.84 * z.real, m[1] + 0.84 * z.imag), color="accent", width=style.CURVE)
        for j, sign in enumerate("+-"):
            y, s = -1.05 - 1.55 * j, STATES[sign + axis]
            clock(c, (x + 0.55, y), s[0], 0.6, "ink")
            clock(c, (x + 1.95, y), s[1], 0.6, "ink")
            c.label((x - 0.05, y), sign + "1", pos="left", size="footnotesize", gap=2)
    c.view(-0.75, 11.4, -3.3, 3.2)
