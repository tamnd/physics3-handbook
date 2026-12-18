"""E1, Chapter 1, fig:chg-square. Four equal charges on a square: the forces on the upper right corner.

q = +1.0 uC at the corners of a square with side a = 0.10 m. On the corner (a, a): two side forces of
F_s = k q^2 / a^2 = 0.899 N, along +x and +y, and the diagonal force F_d = k q^2 / (2 a^2) = 0.449 N, outward. The
sum is F = (sqrt 2 + 1/2) k q^2 / a^2 = 1.72 N along the diagonal. The side forces add to sqrt(2) F_s (the dashed
square), and F_d makes up the rest of F. Forces at 3.4 drawing units per newton; the side of the square is 3 units.
"""

import math

from _e1_01 import charge

from phb.figlib import figure, style

FORCE = "series3"   # forces in teal: the accent cannot sit beside the series colours of the charges

k, q, a = 8.99e9, 1.0e-6, 0.10
FS = k * q * q / a ** 2
FD = k * q * q / (2 * a * a)
F = math.sqrt(2) * FS + FD
assert round(FS, 3) == 0.899 and round(FD, 3) == 0.449 and round(F, 2) == 1.72

A, PN = 3.0, 3.4
U = 1 / math.sqrt(2)

ALT = ("A square with four positive charges at its corners. At the upper right corner, two arrows of 0.899 N point "
       "right and up along the sides, and an arrow of 0.449 N points along the diagonal away from the centre. The "
       "sum of 1.72 N points along the diagonal, outward.")


@figure("e1-01-square", size=(3.4, 3.4), alt=ALT)
def square(c):
    c.polygon([(0, 0), (A, 0), (A, A), (0, A)], color="muted", width=style.CONSTR)
    c.segment((0, 0), (A, A), color="muted", width=style.CONSTR, dash="dashed")
    c.label((A / 2, 0), "a = 0.10\\ \\mathrm{m}", pos="below", size="footnotesize", gap=8)
    o = (A, A)
    s = FS * PN
    t = (A + s, A + s)                       # the tip of the two side forces together
    tf = (A + F * PN * U, A + F * PN * U)    # the tip of the sum
    assert abs(tf[0] - (t[0] + FD * PN * U)) < 1e-12
    c.segment((A + s, A), t, color="muted", width=style.CTRL, dash="dashed")
    c.segment((A, A + s), t, color="muted", width=style.CTRL, dash="dashed")
    c.arrow(o, tf, color="ink", width=style.CURVE)
    c.arrow(o, (A + s, A), color=FORCE, width=style.CURVE)
    c.arrow(o, (A, A + s), color=FORCE, width=style.CURVE)
    c.arrow(o, (A + FD * PN * U, A + FD * PN * U), color=FORCE, width=style.CURVE)
    c.label((A + s, A), "F_\\mathrm{s} = 0.899\\ \\mathrm{N}", pos="below", color=FORCE, size="footnotesize", gap=4)
    c.label((A, A + s), "F_\\mathrm{s} = 0.899\\ \\mathrm{N}", pos="left", color=FORCE, size="footnotesize", gap=4)
    c.label((A + FD * PN * U, A + FD * PN * U), "F_\\mathrm{d} = 0.449\\ \\mathrm{N}", pos=-20,
            color=FORCE, size="footnotesize", gap=3)
    c.label(tf, "F = 1.72\\ \\mathrm{N}", pos="above left", size="small", gap=3)
    for p in ((0, 0), (A, 0), (0, A), (A, A)):
        charge(c, p, 0.24, +1)
