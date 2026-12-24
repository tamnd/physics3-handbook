"""F1, Chapter 12, fig:san-exr-drag (exr:san-drag). The speed of a ball that falls from rest in air, in units of the
terminal speed, against g t / v_t: the two formulas of the exercise, tanh x (solid) and 1 - e^-x (dashed), and the free
fall v = g t (dotted). The figure does not say which formula is right.
"""

import math

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame

ALT = ("A graph of v over v_t, from 0 to 1.2 up, against g t over v_t, from 0 to 4 across. A dotted straight line "
       "of slope 1 starts at the origin. A solid curve, tanh, starts along the dotted "
       "line, bends over and is at 0.76 at 1 and nearly 1 by 3. A dashed curve, 1 minus e to the minus x, starts "
       "along the dotted line too but bends sooner, and is at 0.63 at 1 and 0.95 at 3.")


@figure("f1-12-exr-drag", size=(WIDE, 2.5), alt=ALT)
def drag(c):
    f = Frame(c, (0.0, 4.0), (0.0, 1.2), (0.45, 0.4, 3.5, 2.3))
    f.axes(xlabel=r"$gt/v_\mathrm{t}$", ylabel=r"$v/v_\mathrm{t}$", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1"], grid=False)
    xs = [4.0 * i / 200 for i in range(201)]
    c.path([f(x, math.tanh(x)) for x in xs], color="ink", width=style.VECTOR)
    c.path([f(x, 1 - math.exp(-x)) for x in xs], color="ink", width=style.VECTOR, dash="dashed")
    c.path([f(0, 0), f(1.15, 1.15)], color="ink", width=style.CTRL, dash="dotted")
    c.label(f(1.15, 1.15), "v = gt", pos="right", gap=3)
    c.label(f(2.4, math.tanh(2.4)), r"\tanh(gt/v_\mathrm{t})", pos="above", gap=3)
    c.label(f(2.2, 1 - math.exp(-2.2)), r"1 - \mathrm{e}^{-gt/v_\mathrm{t}}", pos="below right", gap=3)
