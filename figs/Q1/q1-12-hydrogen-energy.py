"""Q1, Chapter 12, fig:wpk-hydrogen-energy. The estimate eq:wpk-h-energy for hydrogen: the kinetic energy
(hbar c)^2/(2 me c^2 r^2) of the spread of momentum (dashed), the potential energy -e^2/(4 pi eps0 r) (dotted) and
their sum (solid), in eV against r in nm, with hbar c = 197.327 eV nm, me c^2 = 510999 eV and
e^2/(4 pi eps0) = 1.43996 eV nm. A thin line marks zero energy. The program checks that the sum is least at
a0 = 0.0529 nm with -13.6 eV.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of energy in electronvolts, from minus 30 to 30, against the distance r in nanometres, from 0 to 0.25. "
       "A thin horizontal line marks zero energy. A dashed curve labelled kinetic falls from the top towards zero. "
       "A dotted curve labelled potential rises from the bottom towards zero. Their sum, a solid curve, comes down "
       "from the top, reaches a minimum at about 0.053 nm and minus 13.6 eV, marked with a dot and labelled a0, and "
       "then rises slowly towards zero.")

HC, MC2, KE = 197.327, 510999.0, 1.43996
A0 = HC ** 2 / (MC2 * KE)


def kin(r):
    return HC ** 2 / (2 * MC2 * r * r)


def pot(r):
    return -KE / r


def tot(r):
    return kin(r) + pot(r)


RS = [0.02 + i * 0.23 / 23000 for i in range(23001)]
RMIN = min(RS, key=tot)
assert abs(RMIN - 0.0529) < 2e-4 and round(tot(RMIN), 1) == -13.6 and round(A0, 4) == 0.0529


def start(f, level):
    """The smallest r on the grid where |f| has come down to the edge of the graph."""
    return next(r for r in [0.005 + i * 1e-5 for i in range(30000)] if abs(f(r)) <= level)


@figure("q1-12-hydrogen-energy", size=(WIDE, 2.9), alt=ALT)
def hydrogen_energy(c):
    g = ph.Frame(c, (0, 0.25), (-30, 30), box=(0, 0, 3.4, 2.4))
    g.axes("r", "E", "nm", "eV", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25), yticks=(-30, -20, -10, 0, 10, 20, 30),
           grid=False)
    c.path([g(0, 0), g(0.25, 0)], color="muted", width=style.CONSTR)
    g.curve(kin, start(kin, 30), 0.25, color="ink", width=style.VECTOR, dash="dashed", n=400)
    g.curve(pot, start(pot, 30), 0.25, color="ink", width=style.VECTOR, dash="dotted", n=400)
    g.curve(tot, start(tot, 30), 0.25, color="accent", width=style.CURVE, n=400)
    c.point(g(A0, tot(A0)), color="accent", r=2.0)
    c.label(g(A0, tot(A0)), "a_0", pos="below", size="footnotesize", gap=3)
    c.text(g(0.075, kin(0.075)), "kinetic", pos="above right", size="footnotesize", gap=2)
    c.text(g(0.11, pot(0.11)), "potential", pos="below right", size="footnotesize", gap=2)
