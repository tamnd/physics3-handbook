"""F5, Chapter 4, fig:drv-vee. The error of the forward and the central difference of sin at 1 against the step.

The dots are the errors |D(h) - cos 1| of forward and central of _f5_04 (Forward and Central of examples/F5/diff) at
h = 10^(-k/2), k = 0, ..., 30: hollow for the forward difference, filled accent for the central one. The dashed lines
are the bounds h sin(1)/2 + 2u sin(1)/h and h^2 cos(1)/6 + u sin(1)/h of sec:drv-best-step, with u = 2^-53. The dotted
verticals mark the best steps BEST_F = 2.11e-8 and BEST_C = 8.03e-6.
"""

import math

from _f5_04 import BEST_C, BEST_F, U, central, forward

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S, C = math.sin(1), math.cos(1)
STEPS = [10 ** (-k / 2) for k in range(31)]
EF = [abs(forward(math.sin, 1, h) - C) for h in STEPS]
EC = [abs(central(math.sin, 1, h) - C) for h in STEPS]
assert min(EC) < 1e-12 and min(EF) > 1e-10 and max(EF + EC) < 1


def lg(x):
    return math.log10(x)


ALT = ("A graph of the size of the error on a logarithmic scale, from below 10 to the -12 to 1, against the step h on "
       "a logarithmic scale, from 10 to the -16 to 1. Hollow dots, labelled forward, fall along a straight line from "
       "about 0.5 at h = 1 to about 10 to the -8 near h = 10 to the -8, then rise, with scatter, to a few times 10 to "
       "the -2 at h = 10 to the -15. Filled dots, labelled central, fall twice as steeply, to between 10 to the -13 "
       "and 10 to the -10 near h = 10 to the -5, then rise, with scatter, to about 10 to the -2. Two dashed lines in "
       "the shape of a V follow the two sets of dots from above. Two dotted vertical lines mark the bottoms of the two"
       " V shapes.")


@figure("f5-04-vee", size=(FULL, 2.5), aspect="auto", alt=ALT)
def vee(c):
    g = ph.Frame(c, (-16.5, 0.5), (-13.5, 0.6), box=(0, 0, 3.8, 2.0))
    g.axes("h", "|\\text{error}|", "", "", xticks=[-16, -12, -8, -4, 0], yticks=[-12, -8, -4, 0],
           xticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], grid=False, xat=-13.5, yat=-16.5)
    g.curve(lambda l: lg(10 ** l * S / 2 + 2 * U * S / 10 ** l), -15.2, 0, color="ink", width=style.CTRL,
            dash="dashed")
    g.curve(lambda l: lg(10 ** (2 * l) * C / 6 + U * S / 10 ** l), -15.5, 0, color="accent", width=style.CTRL,
            dash="dashed")
    for best in (BEST_F, BEST_C):
        c.segment(g(lg(best), -13.5), g(lg(best), 0.3), color="ink", width=style.CONSTR, dash="dotted")
    for h, ef, ec in zip(STEPS, EF, EC):
        if ef > 0:
            g.point(lg(h), lg(ef), r=1.6, hollow=True)
        if ec > 0:
            g.point(lg(h), lg(ec), r=1.6, color="accent")
    c.text(g(-2, lg(EF[4])), "forward", pos="above left")
    c.text(g(-3, lg(EC[6])), "central", pos="below right", color="accent")
