"""Q2, Chapter 10, fig:idp-no-rule. Measured ionization energies, and those of atoms with all electrons in 1s.

All N electrons in one state with the number zeta: E = N(zeta^2 - 2 Z zeta) + N(N - 1)/2 * 5/4 zeta, in rydbergs. The best
zeta is Z - 5(N - 1)/16, and then E = -N zeta^2. The line is the energy of the ion minus that of the atom.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import ions, near  # noqa: E402

RY = 13.6057


def energy(z, n):
    return -n * (z - 5 * (n - 1) / 16) ** 2 * RY


def cost(z):
    return energy(z, z - 1) - energy(z, z)


for z, e, d in ((1, 13.6, 0.05), (2, 23.1, 0.05), (3, 33.7, 0.05), (10, 141, 0.5), (11, 161, 0.5)):
    assert near(cost(z), e, d), (z, cost(z))
assert near(cost(11) / 5.139, 31, 0.5)
ALT = ("The ionization energy against the atomic number from 1 to 12. A black line rises from 14 electronvolts at hydrogen "
       "through 23 at helium and 34 at lithium to more than 160 at sodium. Red dots, the measured values, lie on "
       "the line for hydrogen and helium only. From lithium on they stay below 25.")


@figure("q2-10-no-rule", size=(0.9 * FULL, 2.6), alt=ALT)
def rule(c):
    g = ph.Frame(c, (0, 12), (0, 160), box=(0, 0, 7.2, 3.6))
    g.axes("Z", "E", "", "eV", xticks=range(0, 13, 2), yticks=range(0, 161, 40), over=(0.15, 0.45))
    c.path([g(z, cost(z)) for z in range(1, 12)], color="ink", width=style.CURVE)
    for z, s, e in ions(12):
        g.point(z, e, color="accent", r=2.2)
        if z > 1:
            c.text(g(z, e), s, pos="above", size="footnotesize", gap=3.5, color="accent")
    c.text(g(7.6, 88), "all in 1s", pos="right", size="footnotesize", gap=6)
