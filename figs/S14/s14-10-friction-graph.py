"""S14, Chapter 10, fig:frc-friction-graph (sec:frc-friction). The friction of the floor on the box of ex:frc-box-start
(10 kg, mu_s = 0.5, mu_k = 0.4; BOX_* of _s14_10a.py) against the push of the hand along the floor. Up to the limit
mu_s F_N = 49.05 N the box is at rest and the friction equals the push; at the limit the box slides, and the friction
drops to mu_k F_N = 39.24 N and stays there for any larger push. The axes run to 80 N and 60 N.
"""

from _s14_10a import BOX_KIN, BOX_LIM

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the friction F f against the push, both in newtons, from 0 to 80 newtons across. A straight line rises "
       "from zero, with the friction equal to the push, up to a dot at the limit, marked mu s F N. A dashed line drops "
       "from the dot to a lower level, marked mu k F N, and the graph stays flat at this level to the right. A dotted "
       "line up from the dot splits the graph into two parts, marked box at rest on the left and box slides on the "
       "right.")


@figure("s14-10-friction-graph", size=(4.7, 2.3), aspect="auto", alt=ALT)
def friction_graph(c):
    f = ph.Frame(c, (0, 80), (0, 60), box=(0, 0, 4.0, 2.0))
    f.axes(r"\text{push}", "F_f", "N", "N", xticks=(0, 20, 40, 60, 80), yticks=(0, 20, 40, 60))
    c.path([f(0, 0), f(BOX_LIM, BOX_LIM)], color="series2", width=style.CURVE)
    c.path([f(BOX_LIM, BOX_LIM), f(BOX_LIM, BOX_KIN)], color="series2", width=style.CTRL, dash="dashed")
    c.path([f(BOX_LIM, BOX_KIN), f(80, BOX_KIN)], color="series2", width=style.CURVE)
    c.path([f(BOX_LIM, BOX_LIM), f(BOX_LIM, 60)], color="muted", width=style.CTRL, dash="dotted")
    f.point(BOX_LIM, BOX_LIM, r=2.0, color="series2")
    c.label(f(BOX_LIM, BOX_LIM), r"\mu_s F_N", pos="left", gap=5, color="series2")
    c.label(f(70, BOX_KIN), r"\mu_k F_N", pos="above", gap=4, color="series2")
    c.text(f(22, 52), "box at rest", pos="center")
    c.text(f(66, 52), "box slides", pos="center")
