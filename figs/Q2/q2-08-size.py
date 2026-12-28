"""Q2, Chapter 8, fig:hyd-size. The energy of a cloud of the form exp(-rho/b) against its size b.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LOW, TOP, END = -4.2, 4.2, 4.0
LAWS = ((lambda b: 1 / b ** 2, "series2"), (lambda b: -2 / b, "series1"), (lambda b: 1 / b ** 2 - 2 / b, "ink"))
ALT = ("Three curves against the size b from 0 to 4. The kinetic energy, brown, comes down steeply from the top and "
       "creeps to zero. The potential energy, blue, comes up from below and creeps to zero more slowly. Their sum, "
       "black, falls from the top, crosses zero at one half, has its lowest place at 1 with the energy minus 1, marked"
       " by a dot, and rises slowly towards zero.")
assert LAWS[2][0](0.5) == 0 and LAWS[2][0](1) == -1 and LAWS[2][0](2) == -0.75


@figure("q2-08-size", size=(WIDE, 2.9), alt=ALT)
def size(c):
    g = ph.Frame(c, (0, END), (LOW, TOP), box=(0, 0, 7.6, 4.8))
    g.axes("b", "E", "", "", xticks=[0.5, 1, 2, 3, 4], xticklabels=["0.5", "1", "2", "3", "4"], yticks=[-4, -2, 0, 2, 4], over=(0.3, 0.2))
    c.segment(g(0, 0), g(END, 0), color="muted", width=style.CTRL)
    for f, col in LAWS:
        pts = [(END * i / 800, f(END * i / 800)) for i in range(1, 801)]
        c.path([g(*q) for q in pts if LOW <= q[1] <= TOP], color=col, width=style.CURVE)
    c.point(g(1, -1), color="ink", r=2.3)
    c.text(g(0.62, 1 / 0.62 ** 2), "kinetic energy", pos="above right", color="series2", size="footnotesize", gap=2)
    c.text(g(0.85, -2 / 0.85), "potential energy", pos="below right", color="series1", size="footnotesize", gap=2)
    c.text(g(1, -1), "sum", pos="above", size="footnotesize", gap=5)
