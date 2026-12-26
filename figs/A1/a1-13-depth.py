"""A1, Chapter 13, fig:exo-depth. The transit depth (R_p/R_star)^2 (eq:exo-depth) against the ratio of the radii,
on logarithmic axes, with the Earth, Neptune and Jupiter in front of the Sun.

The radii: the Sun 6.957e8 m, Jupiter 7.149e7 m and the Earth 6.371e6 m (the text), Neptune 2.4622e7 m (the
equatorial radius of the NASA Planetary Fact Sheet). The frame is in log10 units.

Numbers checked below: the Earth k = 0.00916 and delta = 8.4e-5; Jupiter k = 0.1028 and delta = 0.0106; Neptune
delta = 0.00125.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

R_NEP = 2.4622e7
PTS = [("Earth", s.R_EARTH / s.R_SUN), ("Neptune", R_NEP / s.R_SUN), ("Jupiter", s.R_JUP / s.R_SUN)]
assert abs(PTS[0][1] - 0.00916) < 5e-6 and abs(PTS[0][1] ** 2 - 8.4e-5) < 0.05e-5
assert abs(PTS[2][1] - 0.1028) < 5e-5 and abs(PTS[2][1] ** 2 - 0.0106) < 0.00005
assert abs(PTS[1][1] ** 2 - 0.00125) < 0.00001

ALT = ("A graph of the transit depth against the ratio of the radius of the planet to that of the star, both on "
       "logarithmic axes, the ratio from 0.003 to 0.3 and the depth from 10 to the minus 5 to 10 to the minus 1. "
       "A straight line of slope 2 rises across the graph. Three dots on it mark the Earth at a ratio of 0.009 and "
       "a depth of 84 parts in a million, Neptune at 0.035 and 0.13 percent, and Jupiter at 0.10 and 1 percent.")


@figure("a1-13-depth", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def depth(c):
    f = ph.Frame(c, (-2.5, -0.5), (-5.0, -1.0), box=(0, 0, 6.0, 3.4))
    f.axes(r"R_\mathrm{p}/R_\star", r"\delta", "", "", xticks=[-2, -1],
           xticklabels=[r"10^{-2}", r"10^{-1}"], yticks=[-5, -4, -3, -2, -1],
           yticklabels=[r"10^{-5}", r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}"], grid=True)
    f.curve(lambda x: 2 * x, -2.5, -0.5, color="accent", n=2)
    for (name, k), pos in zip(PTS, ("below right", "below right", "below right")):
        f.point(math.log10(k), 2 * math.log10(k), color="ink", r=2.0)
        c.text(f(math.log10(k), 2 * math.log10(k)), name, pos=pos, size="footnotesize")
    c.text(f(-2.4, -1.4), "slope 2", pos="right", size="footnotesize")
