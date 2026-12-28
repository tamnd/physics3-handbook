"""Q2, Chapter 4, fig:qho-high. The density of the state n = 20 and the chance per length of a ball with the same
energy, eq:qho-classical (dashed).
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import state  # noqa: E402

N = 20
A = math.sqrt(2 * N + 1)


def ball(x):
    return 1 / (math.pi * math.sqrt(A * A - x * x))


assert (f"{A:.1f}", f"{ball(0):.3f}", f"{math.pi / A:.2f}") == ("6.4", "0.050", "0.49")
assert f"{max(state(N, i / 100) ** 2 for i in range(800)):.2f}" == "0.25"
ALT = ("The density of the state 20 for x from minus 8 to 8 lengths x 0: twenty-one narrow bumps that touch zero "
       "between each other. In the middle they are 0.1 high, towards the ends they grow higher and wider, and the "
       "last ones reach 0.25 near 6. A dashed curve, for the ball, runs through the middle of the bumps at 0.05 "
       "and shoots up at two dotted lines, at minus 6.4 and 6.4. Beyond these lines the density drops to zero.")


@figure("q2-04-high", size=(FULL, 2.6), alt=ALT)
def high(c):
    g = ph.Frame(c, (-8, 8), (0, 0.28), box=(0, 0, 9.4, 4.0))
    g.axes("x/x_0", "", "", "", xticks=[-8, -6, -4, -2, 0, 2, 4, 6, 8], yticks=[0, 0.1, 0.2], over=(0.15, 0.1))
    for s in (-1, 1):
        c.segment(g(s * A, 0), g(s * A, 0.28), color="muted", width=style.CTRL, dash="dotted")
    g.curve(lambda x: state(N, x) ** 2, n=1200, color="accent")
    end = math.sqrt(A * A - (1 / (math.pi * 0.28)) ** 2)
    xs = [end * math.sin(math.pi * i / 400) for i in range(-200, 201)]
    c.curve([g(x, ball(x)) for x in xs], color="ink", dash="dashed")
