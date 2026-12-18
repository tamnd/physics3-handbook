"""E1, Chapter 1, fig:chg-right-angle. The vector diagram of the example "Two forces at a right angle".

q1 = +2.0 uC at the origin, q2 = -3.0 uC at x = 0.30 m, q3 = +5.0 uC at y = 0.40 m. On q1: F2 = 0.60 N along +x
(towards q2, unlike signs) and F3 = 0.56 N along -y (away from q3, like signs); the sum is 0.82 N at 43 degrees below
the +x axis. Positions are drawn at 8 units per metre and forces at 3.5 units per newton.
"""

import math

from _e1_01 import charge

from phb.figlib import figure, style

FORCE = "series3"   # forces in teal: the accent cannot sit beside the series colours of the charges

k = 8.99e9
q1, q2, q3 = 2.0e-6, -3.0e-6, 5.0e-6
F2 = k * abs(q1 * q2) / 0.30 ** 2
F3 = k * abs(q1 * q3) / 0.40 ** 2
F = math.hypot(F2, F3)
ANG = math.degrees(math.atan2(F3, F2))
assert round(F2, 2) == 0.60 and round(F3, 2) == 0.56 and round(F, 2) == 0.82 and round(ANG) == 43

PM, PN = 8.0, 3.5   # drawing units per metre and per newton

ALT = ("Axes with q1 at the origin, q2 negative on the x axis at 0.30 m and q3 positive on the y axis at 0.40 m. On "
       "q1, F2 of 0.60 N points along plus x and F3 of 0.56 N points along minus y. Their sum F of 0.82 N points 43 "
       "degrees below the x axis, with a dashed rectangle.")


@figure("e1-01-right-angle", size=(3.4, 3.4), alt=ALT)
def right_angle(c):
    X2, Y3 = 0.30 * PM, 0.40 * PM
    c.arrow((-0.7, 0), (X2 + 0.9, 0), color="muted", width=style.AXIS)
    c.arrow((0, -0.7), (0, Y3 + 0.8), color="muted", width=style.AXIS)
    c.label((X2 + 0.9, 0), "x", pos="right", color="muted")
    c.label((0, Y3 + 0.8), "y", pos="above", color="muted")
    a, b = (F2 * PN, 0.0), (0.0, -F3 * PN)
    f = (a[0], b[1])
    c.segment(a, f, color="muted", width=style.CTRL, dash="dashed")
    c.segment(b, f, color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, 0), a, color=FORCE, width=style.CURVE)
    c.arrow((0, 0), b, color=FORCE, width=style.CURVE)
    c.arrow((0, 0), f, color="ink", width=style.CURVE)
    c.angle((0, 0), f, (X2, 0), label="43^\\circ", r=22)
    c.label((a[0] * 0.5, 0), "\\mathbf{F}_2 = 0.60\\ \\mathrm{N}", pos="above", color=FORCE, size="small")
    c.label((0, b[1] * 0.55), "\\mathbf{F}_3 = 0.56\\ \\mathrm{N}", pos="left", color=FORCE, size="small")
    c.label(f, "\\mathbf{F} = 0.82\\ \\mathrm{N}", pos="right", size="small", gap=4)
    charge(c, (0, 0), 0.22, +1)
    c.label((0, 0), "q_1", pos="above left", gap=7)
    charge(c, (X2, 0), 0.22, -1)
    c.label((X2, 0), "q_2", pos="above", gap=7)
    c.label((X2, 0), "0.30\\ \\mathrm{m}", pos="below right", gap=6, size="footnotesize")
    charge(c, (0, Y3), 0.22, +1)
    c.label((0, Y3), "q_3", pos="right", gap=7)
    c.label((0, Y3), "0.40\\ \\mathrm{m}", pos="left", gap=10, size="footnotesize")
