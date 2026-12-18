"""E1, Chapter 1, fig:chg-line-equilibrium. The point of no force between two positive charges on a line.

q1 = +4.0 uC at x = 0 and q2 = +1.0 uC at x = d = 0.30 m. A test charge feels no force at x = d / (1 + sqrt(q2/q1))
= 0.20 m. (a) The charges and the two equal and opposite forces at that point. (b) The x component of the force on a
test charge of +1.0 uC, k q (q1 / x^2 - q2 / (d - x)^2), from x = 0.03 m to 0.27 m: about +40 N at 0.03 m, zero at
0.20 m, about -10 N at 0.27 m.
"""

import math

from _e1_01 import Frame, charge

from phb.figlib import FULL, figure, style

FORCE = "series3"   # forces in teal: the accent cannot sit beside the series colours of the charges

k = 8.99e9
q1, q2, q, d = 4.0e-6, 1.0e-6, 1.0e-6, 0.30
X0 = d / (1 + math.sqrt(q2 / q1))
assert abs(X0 - 0.20) < 1e-12


def fx(x):
    return k * q * (q1 / x ** 2 - q2 / (d - x) ** 2)


assert abs(fx(X0)) < 1e-9 and 39 < fx(0.03) < 41 and -10 < fx(0.27) < -9
assert all(fx(0.03 + i * 0.001) > fx(0.031 + i * 0.001) for i in range(239))   # falls all the way

ALT = ("Upper panel: q1 of 4 microcoulombs at x equal 0 and q2 of 1 microcoulomb at x equal 0.30 m, with a small "
       "positive test charge at 0.20 m where two equal and opposite arrows meet. Lower panel: the x component of the "
       "force on a positive test charge of 1 microcoulomb against x from 0.03 to 0.27 m. The curve falls from large "
       "positive values, crosses zero at x equal 0.20 m, and goes to large negative values near q2.")

SX = 30.0          # drawing units per metre
YA = 6.6           # the height of the line of panel (a)


@figure("e1-01-line-equilibrium", size=(FULL, 3.5), alt=ALT)
def line_equilibrium(c):
    # (a) the charges on the line
    c.segment((-0.6, YA), (d * SX + 0.9, YA), color="muted", width=style.CONSTR)
    charge(c, (0, YA), 0.36, +1)
    charge(c, (d * SX, YA), 0.24, +1)
    c.label((0, YA + 0.36), "q_1 = 4.0\\ \\mu\\mathrm{C}", pos="above", size="small")
    c.label((d * SX, YA + 0.24), "q_2 = 1.0\\ \\mu\\mathrm{C}", pos="above", size="small")
    p = (X0 * SX, YA)
    c.arrow(p, (p[0] + 1.5, YA), color=FORCE, width=style.CURVE)
    c.arrow(p, (p[0] - 1.5, YA), color=FORCE, width=style.CURVE)
    c.label((p[0] + 1.5, YA), "\\mathbf{F}_1", pos="above", color=FORCE, size="small")
    c.label((p[0] - 1.5, YA), "\\mathbf{F}_2", pos="above", color=FORCE, size="small")
    c.point(p, r=2.4, color="series5")
    c.label(p, "q", pos="below", gap=4)
    c.text((-1.6, YA + 0.6), "(a)", pos="center")
    # (b) the force against x
    f = Frame(c, (0, 0.32), (-14, 44), (0, 0, 0.32 * SX, 5.0))
    f.axes(xlabel="x\\ (\\mathrm{m})", ylabel="F_x\\ (\\mathrm{N})", xticks=[0.1, 0.2, 0.3],
           yticks=[-10, 10, 20, 30, 40], xat=0, yat=0, xticklabels=["0.10", "0.20", "0.30"])
    c.curve(f.fn(fx, 0.03, 0.27, 240), color=FORCE)
    c.segment(f(0.20, 0), (X0 * SX, YA - 0.5), color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(0.20, 0), r=2.2)
    c.text((-1.6, 5.4), "(b)", pos="center")
