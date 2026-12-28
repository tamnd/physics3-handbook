"""Q2, Chapter 2, fig:sst-second-difference. Three points of a curve with the step h, and the height s of the middle
point above the chord through its neighbours. The curve is a parabola, for which the second difference is exact.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("An arch over an axis with three points marked x j minus 1, x j and x j plus 1, equally far apart. Dots "
       "lie on the arch above the three points. A dashed straight line joins the two outer dots. The middle dot "
       "lies above this line, and a double arrow marks the height s between the line and the dot.")


def arch(x):
    return 2.6 - 0.45 * x * x + 0.25 * x


assert abs(arch(0) - (arch(1) + arch(-1)) / 2 - 0.45) < 1e-12


@figure("q2-02-second-difference", size=(WIDE, 2.2), alt=ALT)
def second_difference(c):
    g = ph.Frame(c, (-1.9, 1.9), (0, 3.0), box=(0, 0, 7.4, 3.6))
    g.axes("x", r"\psi", "", "", xticks=[], yticks=[], over=(0.25, 0.1))
    g.curve(arch, -1.7, 1.7, color="accent")
    c.segment(g(-1, arch(-1)), g(1, arch(1)), color="ink", width=style.VECTOR, dash="dashed")
    mean = (arch(1) + arch(-1)) / 2
    ph.dimension(c, g(0, mean), g(0, arch(0)), "s", offset=0)
    for k, name in ((-1, "j-1"), (0, "j"), (1, "j+1")):
        c.segment(g(k, 0), g(k, arch(k) if k else mean), color="muted", width=style.CTRL, dash="dotted")
        c.point(g(k, arch(k)), color="accent", r=2.6)
        c.label(g(k, 0), f"x_{{{name}}}", pos="below", size="footnotesize")
        c.label(g(k, arch(k)), rf"\psi_{{{name}}}", pos="above", gap=4)
    ph.dimension(c, g(0, 0.35), g(1, 0.35), "h", offset=0)
