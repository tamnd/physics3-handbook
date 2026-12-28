"""Q2, Chapter 6, fig:cmt-ex-line. A line of atoms at rest and a line of a warm gas with the same width at half height.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = 1.0                              # half the width at half height, MHz


def rest(f):
    return 1 / (1 + (f / W) ** 2)


def warm(f):
    return 2 ** -((f / W) ** 2)


assert rest(W) == warm(W) == 0.5 and abs(rest(3) - 0.1) < 1e-12 and warm(3) < 0.002
assert f"{1000 / (2 * math.pi * 2 * W):.0f}" == "80"
ALT = ("Two peaks with equal height on squared paper, against the frequency from minus 5 to 5 megahertz. Both have half their "
       "height at minus 1 and plus 1. The dashed peak is zero beyond 3 megahertz. The solid one still has one tenth at 3 "
       "and falls off slowly.")


@figure("q2-06-ex-line", size=(FULL, 2.7), alt=ALT)
def ex_line(c):
    g = ph.Frame(c, (-5, 5), (0, 1.1), box=(0, 0, 9.0, 4.0))
    for i in range(-10, 11):
        c.segment(g(i / 2, 0), g(i / 2, 1.1), color="light", width=style.GRID)
    for i in range(23):
        c.segment(g(-5, i / 20), g(5, i / 20), color="light", width=style.GRID)
    g.axes("f", "", "MHz", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.5, 1], over=(0.15, 0.1))
    g.curve(rest, n=300, color="accent")
    g.curve(warm, n=300, color="ink", dash="dashed")
