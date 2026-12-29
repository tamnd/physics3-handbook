"""Q2, Chapter 10, fig:idp-space-spin. The space part and the spin part of two electrons, and the sign of the whole in a swap.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import pair, shade  # noqa: E402

PIC = ((1, 6.0), (-1, 9.4))
ALT = ("A table with two columns and two rows. The first column has the symmetric space part, two dark spots on the diagonal of a "
       "square, and the second one the antisymmetric space part, two dark spots off the diagonal. The first row is the "
       "singlet, up down minus down up. The second row is the triplet: up up, up down plus down up, and down down. The cells "
       "symmetric with singlet and antisymmetric with triplet have a red minus sign, the other two a grey plus sign.")


@figure("q2-10-space-spin", size=(FULL, 2.9), alt=ALT)
def table(c):
    for sign, x in PIC:
        f = ph.Frame(c, (0, 1), (0, 1), box=(x - 0.95, 3.2, x + 0.95, 5.1))
        shade(c, pair(1, 2, sign), f, 9, 4.75)
        c.path([f(0, 0), f(1, 0), f(1, 1), f(0, 1)], width=style.CTRL, closed=True)
        c.segment(f(0, 0), f(1, 1), color="muted", width=style.CTRL, dash="dashed")
        c.text((x, 5.4), "symmetric ($+$)" if sign > 0 else "antisymmetric ($-$)")

    def spin(x, y, up):
        c.arrow((x, y - 0.24 * up), (x, y + 0.24 * up), width=style.VECTOR)

    for y, spins, name in ((2.2, -1, "singlet ($-$)"), (0.7, 1, "triplet ($+$)")):
        c.text((0, y + 0.42), name, pos="right", gap=0)
        groups = ((0.15, "du", spins),) if spins < 0 else ((0.15, "uu", 0), (1.25, "ud", 1), (3.35, "dd", 0))
        for x, kind, mix in groups:
            if mix:
                for k, d in enumerate((1, -1, -1, 1)):
                    spin(x + 0.22 * (k % 2) + 0.95 * (k // 2), y - 0.25, d)
                c.label((x + 0.585, y - 0.25), "+" if mix > 0 else "-", pos="center")
            else:
                for k in (0, 1):
                    spin(x + 0.22 * k, y - 0.25, 1 if kind == "uu" else -1)
        for sign, x in PIC:
            whole = sign * spins
            box = [(x - 1.4, y - 0.62), (x + 1.4, y - 0.62), (x + 1.4, y + 0.62), (x - 1.4, y + 0.62)]
            if whole < 0:
                c.region(box, color="accent")
            c.path(box, color="accent" if whole < 0 else "muted", width=style.CTRL, closed=True)
            c.label((x, y), "-" if whole < 0 else "+", pos="center", color="accent" if whole < 0 else "muted", size="large")
