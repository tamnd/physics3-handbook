"""M2, Chapter 1, fig:sho-misc-speed-force. The speed and the force across one swing, against the position.

From @eq:sho-energy, (1/2) m v^2 + (1/2) k x^2 = (1/2) k A^2, so |v| = v_max sqrt(1 - x^2/A^2), largest at x = 0 and zero at the turning points. From
F = -k x, the force is zero at x = 0 and largest in size at the turning points, where it points back toward the
middle. Both are drawn as fractions of their largest values, so the two curves share one axis.
"""

import math

from _m2_01 import ACC, V

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph against the position x from minus A to A, with a vertical axis from minus 1 to 1. The speed, as a "
       "fraction of its largest value, is a half ellipse: zero at minus A, one at the middle and zero again at A. The "
       "force, as a fraction of its largest size, is a straight line that falls from plus 1 at minus A, through zero "
       "at the middle, to minus 1 at A. Dots mark the turning points, where the speed is zero and the force is "
       "largest, and the middle, where the speed is largest and the force is zero.")


@figure("m2-01-misc-speed-force", size=(FULL, 2.4), alt=ALT)
def misc(c):
    f = ph.Frame(c, (-1.2, 1.2), (-1.15, 1.15), box=(0, 0, 5.0, 2.8))
    f.axes("x", "", xticks=[-1, 0, 1], xticklabels=["-A", "", "A"], yticks=[-1, 0, 1], xat=0, grid=False)
    f.curve(lambda x: math.sqrt(max(0.0, 1 - x * x)), -1, 1, color=V, n=400)
    f.curve(lambda x: -x, -1, 1, color=ACC, dash="dotted")
    for x in (-1, 1):
        f.point(x, 0, r=2.0, color=V)
        f.point(x, -x, r=2.0, color=ACC)
        c.segment(f(x, -1.1), f(x, -0.2), color="muted", width=style.CONSTR, dash="dashed")
        c.segment(f(x, 0.1), f(x, 1.1), color="muted", width=style.CONSTR, dash="dashed")
    f.point(0, 1, r=2.0, color=V)
    f.point(0, 0, r=2.0, color=ACC)
    c.label(f(0.55, math.sqrt(1 - 0.55 ** 2)), "|v|/v_\\mathrm{max}", pos="above right", color=V, gap=3)
    c.label(f(0.55, -0.55), "F/(kA)", pos="below left", color=ACC, gap=4)
    c.text(f(-1, 1.1), "turning point", pos="above right", size="small", gap=2)
    c.text(f(1, 1.1), "turning point", pos="above left", size="small", gap=2)
