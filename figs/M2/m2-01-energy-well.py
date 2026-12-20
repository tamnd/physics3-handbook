"""M2, Chapter 1, fig:sho-energy-well. The energy diagram of the oscillator.

U = (1/2) k x^2 with the energy E = (1/2) k A^2, in units with k = A = 1. The turning points are at x = -A and +A.
At x = 0.5 A the bar from the axis to the parabola is U and the bar from the parabola to E is K.
"""

from _m2_01 import KIN, POT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = 0.7
ALT = ("A graph of energy against position from minus 1.4 A to 1.4 A. A parabola U with its lowest point at the "
       "origin, and a horizontal line E that meets the parabola at x = minus A and x = A, marked with dots. At a "
       "position x between 0 and A, a vertical bar from the axis to the parabola is labelled U, and a bar from the "
       "parabola up to the line E is labelled K.")


@figure("m2-01-energy-well", size=(FULL, 2.4), alt=ALT)
def well(c):
    f = ph.Frame(c, (-1.45, 1.45), (0, 1.05), box=(0, 0, 5.6, 3.0))
    f.axes("x", "U", xticks=[-1, 0, 1], xticklabels=["-A", "0", "A"], yticks=[], yat=0)
    f.curve(lambda x: 0.5 * x * x, -1.42, 1.42, color=POT, width=style.CURVE)
    f.curve(lambda x: 0.5, -1.45, 1.45, color="ink", width=style.VECTOR)
    c.label(f(1.45, 0.5), "E", pos="right", gap=3)
    for x in (-1, 1):
        f.point(x, 0.5, r=2.0)
        c.segment(f(x, 0), f(x, 0.5), color="muted", width=style.CONSTR, dash="dashed")
    u = 0.5 * XS * XS
    c.segment(f(XS, 0), f(XS, u), color=POT, width=2.4)
    c.segment(f(XS, u), f(XS, 0.5), color=KIN, width=2.4)
    c.label(f(XS, u / 2), "U", pos="right", color=POT, gap=3)
    c.label(f(XS, (u + 0.5) / 2), "K", pos="left", color=KIN, gap=3)
    c.label(f(XS, 0), "x", pos="below", gap=3)
