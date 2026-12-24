"""R1, Chapter 1, fig:gal-beta-squared. The difference of the two round trips in units of 2L/c, the exact
1/(1 - b^2) - 1/sqrt(1 - b^2) (diff of _r1_01, which keeps its digits at small beta), against beta from 1e-5 to 0.9
on log scales, with the change beta/2 of a one-way trip over L, in the same units, dashed. At beta = 1e-4 the exact
difference is 5e-9, ten thousand times less than the 5e-5 of the one-way trip.
"""

import math

from _r1_01 import diff

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert abs(diff(1e-4) / 5e-9 - 1) < 1e-7
assert round((1e-4 / 2) / diff(1e-4)) == 10000
# the exact curve follows beta^2/2: within 1.3 percent up to beta = 0.1, a line of slope 2
assert abs(diff(0.1) / 0.005 - 1) < 0.013
assert abs((math.log10(diff(1e-3)) - math.log10(diff(1e-4))) - 2) < 1e-6

ALT = ("A graph on log scales of the difference of the two round trips, in units of 2 L over c, from 10 to the minus "
       "10 to 10, against beta from 10 to the minus 5 to 1. The exact curve is a straight line of slope 2, equal to "
       "beta squared over 2, that bends up only near beta equal to 1. A dashed line of slope 1 shows beta over 2. "
       "A dot at beta equal to 10 to the minus 4, the speed of the Earth, sits at 5 times 10 to the minus 9 on the "
       "solid line, far below the dashed line at 5 times 10 to the minus 5.")


def ld(lb: float) -> float:
    return math.log10(diff(10 ** lb))


@figure("r1-01-beta-squared", size=(0.8 * WIDE, 2.5), aspect="auto", alt=ALT)
def beta_squared(c):
    f = ph.Frame(c, (-5, 0), (-10, 1), box=(0, 0, 3.0, 2.4))
    f.axes(r"\beta", r"(t_\parallel - t_\perp)/(2L/c)", "", "", xticks=[-5, -4, -3, -2, -1, 0],
           xticklabels=[r"10^{-5}", r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"],
           yticks=[-10, -8, -6, -4, -2, 0], yticklabels=[r"10^{-10}", r"10^{-8}", r"10^{-6}", r"10^{-4}",
                                                         r"10^{-2}", "1"])
    f.curve(lambda x: x - math.log10(2), -5, 0, color="muted", width=style.VECTOR, dash="dashed")
    c.label(f(-1.2, -1.2 - math.log10(2)), r"\beta/2", pos="above left", color="mutedtext")
    f.curve(ld, -5, math.log10(0.9), color="accent", n=300)
    c.label(f(-2.4, ld(-2.4)), r"\beta^2/2", pos="below right", color="accent")
    f.point(-4, ld(-4), color="accent", r=2.4)
    f.point(-4, -4 - math.log10(2), color="mutedtext", r=2.0)
    c.text(f(-4, ld(-4)), "Earth", pos="right", gap=4)
