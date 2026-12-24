"""Q1, Chapter 9, fig:frh-fraction. The share of its kinetic energy that a particle of mass m gives to a body of mass
M at rest in a head-on elastic collision, 4q/(1 + q)^2 with q = M/m (eq:frh-elastic-fraction), against q on
logarithmic axes. The dots are an electron on atoms of hydrogen, helium, neon, argon and mercury, with the standard
atomic weights 1.008, 4.002602, 20.1797, 39.948 and 200.592 and m_e = 5.48579909065e-4 u (CODATA 2022), and an
electron on an electron (q = 1).
The program checks the shares of the text: 1.094e-5 for mercury and 2.17e-3 for hydrogen.
"""

import math

from _q1_01 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph on logarithmic axes of the share of the kinetic energy given away in a head-on elastic collision, "
       "from ten to the minus 6 to 1, against the mass ratio M over m from 1 to one million. The curve starts at 1 "
       "for equal masses and then falls as a straight line of slope minus 1. Dots on the curve are labelled electron "
       "at 1, H near 1800, He near 7300, Ne near 37 000, Ar near 73 000 and Hg near 366 000, where the share is about "
       "ten to the minus 5.")

ME_U = 5.48579909065e-4
ATOMS = [("electron", ME_U), ("H", 1.008), ("He", 4.002602), ("Ne", 20.1797), ("Ar", 39.948), ("Hg", 200.592)]


def share(q: float) -> float:
    return 4 * q / (1 + q) ** 2


assert f"{share(200.592 / ME_U):.3e}" == "1.094e-05" and f"{share(1.008 / ME_U):.2e}" == "2.17e-03"


@figure("q1-09-fraction", size=(FULL, 2.8), alt=ALT)
def fraction(c):
    g = ph.Frame(c, (0, 6), (-6, 0), box=(0, 0, 7.4, 4.0))
    c.path([g(0, -6), g(6, -6) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([g(0, -6), g(0, 0) + (0, 0.25)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, 0, 6, -6, "x", labels={0: "1"})
    log_ticks(c, g, -6, 0, 0, "y", labels={0: "1"})
    c.label(g(6, -6) + (0.25, 0), r"M/m", pos="right", gap=3)
    c.text(g(0, 0) + (0.15, 0.25), "share of the kinetic energy given away", pos="right", size="footnotesize")
    g.curve(lambda x: math.log10(share(10 ** x)), 0, 6, color="series1", width=style.CURVE)
    for name, m in ATOMS:
        q = m / ME_U
        x, y = math.log10(q), math.log10(share(q))
        c.point(g(x, y), color="ink", r=2.0)
        if name == "electron":
            c.text(g(x, y) + (0.05, -0.3), name, pos="right", size="footnotesize", gap=3)
        else:
            c.text(g(x, y), name, pos="above right", size="footnotesize", gap=3)
