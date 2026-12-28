"""M3, Chapter 6, fig:sml-couplings. One double pendulum of two equal bobs on rods of one length, drawn at theta_1 =
20 degrees and theta_2 = 35 degrees, in two sets of coordinates: (a) the angles of the rods from the vertical, which
the mass matrix couples; (b) the sideways shifts x_1 and x_2 of the bobs from the vertical through the pivot, which
the stiffness matrix couples."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1, T2 = math.radians(20), math.radians(35)
LR = 1.0
O = np.array([0.0, 0.0])
B1 = O + LR * np.array([math.sin(T1), -math.cos(T1)])
B2 = B1 + LR * np.array([math.sin(T2), -math.cos(T2)])
ALT = ("Two panels, each with the same double pendulum hanging from a ceiling, both rods leaning to the right, the "
       "lower one more. (a) The angles theta 1 and theta 2 of the rods are marked from dashed vertical lines, one "
       "through the pivot and one through the upper bob. (b) A dashed vertical line runs down from the pivot, and "
       "two horizontal arrows from it to the bobs mark their sideways shifts x 1 and x 2.")


def pendulum(c):
    ph.ceiling(c, -0.4, 0.4, 0.0)
    c.segment(tuple(O), tuple(B1), color="ink", width=ph.PART)
    c.segment(tuple(B1), tuple(B2), color="ink", width=ph.PART)
    for p in (B1, B2):
        ph.ball(c, tuple(p), r=0.09, fill="accent", k=0.6)
    c.view(-0.6, 1.4, -2.05, 0.2)


@figure("m3-06-couplings", size=(0.8 * FULL, 2.5), panels=2, alt=ALT)
def couplings(a, b):
    pendulum(a)
    a.segment(tuple(O), tuple(O - (0, 0.8)), color="muted", width=style.CTRL, dash="dashed")
    a.segment(tuple(B1), tuple(B1 - (0, 0.7)), color="muted", width=style.CTRL, dash="dashed")
    a.angle(tuple(O), tuple(O - (0, 1)), tuple(B1), r"\theta_1", r=24)
    a.angle(tuple(B1), tuple(B1 - (0, 1)), tuple(B2), r"\theta_2", r=24)
    a.caption = r"angles: $\mathsf{M}$ couples"
    pendulum(b)
    b.segment(tuple(O), (0.0, B2[1] - 0.1), color="muted", width=style.CTRL, dash="dashed")
    for p, name in ((B1, "x_1"), (B2, "x_2")):
        b.arrow((0.0, p[1]), (p[0] - 0.1, p[1]), color="ink", width=style.CTRL, label=name, pos="below", at=0.5)
    b.caption = r"shifts: $\mathsf{K}$ couples"
