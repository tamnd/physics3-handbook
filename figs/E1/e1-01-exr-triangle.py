"""E1, Chapter 1, fig:chg-exr-triangle. Three charges on an equilateral triangle with side 0.10 m: q1 = q2 = +2.0 uC
at the base corners and q3 = -2.0 uC at the top. No forces are drawn: the problem asks for the vector diagram.
"""

import math

from _e1_01 import charge

from phb.figlib import figure, style

A = 3.0
P1, P2, P3 = (0.0, 0.0), (A, 0.0), (A / 2, A * math.sqrt(3) / 2)

ALT = ("An equilateral triangle with side 0.10 m. Two positive charges q1 and q2 of 2.0 microcoulombs are at the "
       "base corners, and a negative charge q3 of minus 2.0 microcoulombs is at the top corner.")


@figure("e1-01-exr-triangle", size=(3.2, 2.4), alt=ALT)
def exr_triangle(c):
    c.polygon([P1, P2, P3], color="muted", width=style.CONSTR)
    c.label((A / 2, 0), "0.10\\ \\mathrm{m}", pos="below", size="footnotesize", gap=4)
    c.label(((P2[0] + P3[0]) / 2, P3[1] / 2), "0.10\\ \\mathrm{m}", pos="right", size="footnotesize", gap=4)
    charge(c, P1, 0.24, +1)
    charge(c, P2, 0.24, +1)
    charge(c, P3, 0.24, -1)
    c.label(P1, "q_1 = +2.0\\ \\mu\\mathrm{C}", pos="left", gap=10, size="small")
    c.label(P2, "q_2 = +2.0\\ \\mu\\mathrm{C}", pos="right", gap=10, size="small")
    c.label(P3, "q_3 = -2.0\\ \\mu\\mathrm{C}", pos="above", gap=10, size="small")
