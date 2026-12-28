"""Q2, Chapter 8, fig:hyd-ground. The ground state u in its well, and a cut through psi.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

UP = 2.2
ALT = ("a: the well minus 2 over rho comes up from below and creeps towards zero. A grey line lies at the energy minus 1. On this line stands "
       "the red function u: it starts at zero at the left, has its top at rho equal to 1 and ends in a long tail. A dot marks the place rho equal to 2, where the "
       "grey line meets the well. b: psi along a line through the proton: a sharp peak at the centre that falls in the same way to both sides.")


def u(r):
    return r * math.exp(-r)


@figure("q2-08-ground", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def ground(a, b):
    g = ph.Frame(a, (0, 7), (-2.6, 0.35), box=(0, 0, 4.8, 4.0))
    g.axes(r"\rho", r"\varepsilon", "", "", xticks=[1, 2, 4, 6], xticklabels=["", "2", "4", "6"], yticks=[-2, -1, 0], xat=0, over=(0.2, 0.2), grid=False)
    a.path([g(x / 100, -2 / (x / 100)) for x in range(78, 701)], color="ink", width=style.VECTOR)
    a.segment(g(0, -1), g(7, -1), color="muted", width=style.CTRL)
    a.region([g(x / 50, -1 + UP * u(x / 50)) for x in range(351)] + [g(7, -1), g(0, -1)], k=0.85)
    a.path([g(x / 50, -1 + UP * u(x / 50)) for x in range(351)], color="accent", width=style.CURVE)
    a.helper(g(2, -1), g(2, -1 + UP * u(2)))
    a.point(g(2, -1 + UP * u(2)), color="accent", r=2.0)
    a.label(g(3.1, -1 + UP * u(3.1)), "u", pos="above right", color="accent", size="footnotesize", gap=1)
    a.label(g(0.95, -2.1), r"-2/\rho", pos="right", size="footnotesize", gap=4)
    h = ph.Frame(b, (-4, 4), (0, 1.08), box=(0, 0, 4.8, 4.0))
    h.axes("r/a", r"\psi/\psi(0)", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1], yat=0, over=(0.2, 0.2), grid=False)
    b.path([h(x / 50, math.exp(-abs(x / 50))) for x in range(-200, 201)], color="accent", width=style.CURVE)
    a.caption, b.caption = "the function $u$ in its well", r"a cut through $\psi$"
