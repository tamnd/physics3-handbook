"""M1, Chapter 4, fig:capstan-curve. The capstan factor e^(mu_s theta) against the number of turns, on a log scale.

The largest ratio F_T,1/F_T,2 = e^(2 pi mu_s n) for n turns, for mu_s = 0.20, 0.30 and 0.50. The vertical axis is
log10 of the ratio, so each curve is a straight line with the slope 2 pi mu_s log10(e) per turn. The marks on the line
of mu_s = 0.30 are the numbers of the text: 6.6 for one turn and 286 for three turns.
"""

import math

from _m1_04 import Frame

from phb.figlib import WIDE, figure, style


def ratio(mu, n):
    return math.exp(2 * math.pi * mu * n)


assert abs(ratio(0.30, 1) - 6.59) < 0.01 and abs(ratio(0.30, 3) - 286.0) < 0.5

ALT = ("A graph of the largest ratio of the load to the holding pull, on a logarithmic scale from 1 to 10000, against "
       "the number of turns from 0 to 3. Three straight lines start at 1 with no turns: the steepest for a "
       "coefficient of 0.50 reaches about 12000 at three turns, the middle one for 0.30 passes 6.6 at one turn and 286 "
       "at three turns, and the lowest one for 0.20 reaches about 43 at three turns.")


@figure("m1-04-capstan-curve", size=(WIDE, 2.5), alt=ALT)
def capstan_curve(c):
    f = Frame(c, (0, 3), (0, 4.3), (0, 0, 7.0, 4.0))
    f.axes(xlabel="\\text{turns}", ylabel="F_{T,1}/F_{T,2}", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3],
           xticklabels=["0", "", "1", "", "2", "", "3"], yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"])
    for mu, col, dash, lab in ((0.20, "series1", "dashed", 2.0), (0.30, "series2", "solid", 2.15),
                               (0.50, "series3", "dotted", 2.45)):
        c.curve(f.fn(lambda n: math.log10(ratio(mu, n)), 0, 3, 2), color=col, dash=dash)
        y = math.log10(ratio(mu, lab))
        side = "above left" if mu > 0.25 else "below right"
        c.label(f(lab, y), f"\\mu_s = {mu:.2f}", pos=side, size="footnotesize", color=col)
    for n, v in ((1, "6.6"), (3, "286")):
        y = math.log10(ratio(0.30, n))
        c.point(f(n, y), color="series2", r=2.0)
        c.label(f(n, y), v, pos="above left" if n == 1 else "right", size="footnotesize", color="series2")
