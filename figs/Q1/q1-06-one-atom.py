"""Q1, Chapter 6, fig:rth-one-atom. The angle by which Thomson's sphere turns an alpha particle against the impact
parameter, eq:rth-thomson-deflection, in units of theta_max of eq:rth-thomson-max: theta/theta_max =
2 (b/R) sqrt(1 - b^2/R^2), largest at b = R/sqrt(2)."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the angle theta over theta max, from 0 to 1.1, against the impact parameter b over R, from 0 to 1. "
       "A curve rises from zero at the origin to a top of 1 at b over R equal to 0.71, marked by a dotted vertical "
       "line, and falls steeply back to zero at b over R equal to 1.")


def turn(x: float) -> float:
    return 2 * x * math.sqrt(max(0.0, 1 - x * x))


assert f"{turn(1 / math.sqrt(2)):.3f}" == "1.000"


@figure("q1-06-one-atom", size=(WIDE, 2.3), alt=ALT)
def one_atom(c):
    g = ph.Frame(c, (0, 1), (0, 1.1), box=(0, 0, 5.0, 2.6))
    g.axes("b/R", r"\theta/\theta_\mathrm{max}", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
    g.curve(turn, 0, 1, n=400)
    x = 1 / math.sqrt(2)
    c.segment(g(x, 0), g(x, 1), color="ink", width=style.CTRL, dash="dotted")
    c.label(g(x, 0), "0.71", pos="above right", gap=2)
