"""F5, Chapter 4, fig:drv-richardson. The columns of Richardson's table for the derivative of sin at 1.

richardson(sin, 1, 0.8, 11) of _f5_04 (Richardson of examples/F5/diff): row i starts with the central difference at
h_i = 0.8/2^i. Each column j is drawn against the smallest step h_i of its entries: hollow ink dots for the central
differences (j = 0), filled ink dots for one step of extrapolation, filled accent dots for two and hollow accent dots
for three. Errors below 1e-16 are left out.
"""

import math

from _f5_04 import richardson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, H0 = 11, 0.8
TABLE = richardson(math.sin, 1, H0, N)
ERR = [[abs(v - math.cos(1)) for v in row] for row in TABLE]
assert ERR[3][3] < 1e-10 and ERR[10][0] > 1e-8


def lg(x):
    return math.log10(x)


ALT = ("A graph of the size of the error on a logarithmic scale, from 10 to the -16 to 0.1, against the step h on "
       "a logarithmic scale, from about 0.001 to 1. Four sets of dots fall along straight lines as h shrinks, each "
       "steeper than the one before. Hollow black dots, labelled central, fall from about 0.06 to about 10 to the -7. "
       "Filled black dots, labelled one step, fall from about 5 times 10 to the -4 to below 10 to the -13. Filled "
       "accent dots, labelled two steps, and hollow accent dots, labelled three steps, fall faster still and stop "
       "near 10 to the -15.")

STYLE = [("ink", True), ("ink", False), ("accent", False), ("accent", True)]


@figure("f5-04-richardson", size=(FULL, 2.5), aspect="auto", alt=ALT)
def rich(c):
    g = ph.Frame(c, (-3.3, 0.15), (-16.5, -0.5), box=(0, 0, 3.8, 2.0))
    g.axes("h", "|\\text{error}|", "", "", xticks=[-3, -2, -1, 0], yticks=[-16, -12, -8, -4],
           xticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"],
           yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}"], grid=False, xat=-16.5, yat=-3.3)
    for j, (color, hollow) in enumerate(STYLE):
        for i in range(j, N):
            e = ERR[i][j]
            if e >= 1e-16:
                g.point(lg(H0 / 2 ** i), lg(e), r=1.7, color=color, hollow=hollow)
    c.text(g(lg(H0), lg(ERR[0][0])), "central", pos="above")
    c.text(g(lg(H0 / 2), lg(ERR[1][1])), "one step", pos="right")
    c.text(g(lg(H0 / 4), lg(ERR[2][2])), "two steps", pos="right", color="accent")
    c.text(g(lg(H0 / 8), lg(ERR[3][3])), "three steps", pos="right", color="accent")
