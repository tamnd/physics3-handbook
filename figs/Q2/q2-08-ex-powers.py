"""Q2, Chapter 8, fig:hyd-ex-powers. The energy 1/b^2 - 2/b^s of a cloud for the powers s = 1, 1/2 and 3.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LAWS = [("A", 1, "ink"), ("B", 0.5, "series2"), ("C", 3, "series1")]
LOW, TOP, END = -2.6, 2.2, 5.0


def energy(b, s):
    return b ** -2 - 2 * b ** -s


assert abs(min((energy(i / 1000, 0.5), i / 1000) for i in range(100, 5000))[1] - 1.587) < 0.002 and abs(energy(1.587, 0.5) + 1.19) < 0.005
ALT = ("Three curves of the energy against the size b from 0 to 5. A falls from the top, has its lowest place at 1 with the energy minus 1 and rises slowly. B falls "
       "from the top, has its lowest place at 1.6 with the energy minus 1.2 and stays low. C comes up steeply from far below at the left, crosses zero at 2 and stays just above zero.")


@figure("q2-08-ex-powers", size=(WIDE, 2.8), alt=ALT)
def powers(c):
    g = ph.Frame(c, (0, END), (LOW, TOP), box=(0, 0, 7.8, 4.6))
    g.axes("b", "E", "", "", xticks=[1, 2, 3, 4, 5], yticks=[-2, -1, 0, 1, 2], over=(0.3, 0.2))
    c.segment(g(0, 0), g(END, 0), color="muted", width=style.CTRL)
    for name, s, col in LAWS:
        pts = [(END * i / 1000, energy(END * i / 1000, s)) for i in range(1, 1001)]
        c.path([g(*q) for q in pts if LOW <= q[1] <= TOP], color=col, width=style.CURVE)
    c.text(g(3.0, energy(3.0, 1)), "A", pos="above", size="footnotesize", gap=3)
    c.text(g(3.0, energy(3.0, 0.5)), "B", pos="below", size="footnotesize", color="series2", gap=3)
    c.text(g(0.97, energy(0.97, 3) if energy(0.97, 3) > LOW else -1.0), "C", pos="right", size="footnotesize", color="series1", gap=4)
