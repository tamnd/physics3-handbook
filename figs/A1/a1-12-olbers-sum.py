"""A1, Chapter 12, fig:bbg-olbers-sum. Olbers's paradox as a sum, and the way out.

The model (figs/A1/_a1_12b.py): an endless, unchanging, flat space with one star like the Sun in each cube 4000
light-years on a side (n = 5.4e8 stars per cubic megaparsec, about 1e11 stars in a galaxy like the Milky Way and
about 0.005 such galaxies per cubic megaparsec), each of radius R = 6.957e8 m (the nominal solar radius, IAU 2015
Resolution B3, prsa2016). A line of sight meets a star after a mean free path lambda = 1 / (n pi R^2) = 3.56e40 m,
or 3.8e24 light-years, and the light takes lambda / c = 3.8e24 years to cross it.

(a) The light of the sky, in units of the surface brightness of the Sun, against the distance R out to which the
shells of stars are added. Each shell gives the same light, so the sum grows as R / lambda, without end (dashed). In
a universe of age 13.8 Gyr (planck2020) only the light from within 13.8 Gly has had time to arrive, and the sum stops
there, at 3.7e-15 of the surface of the Sun (the accent curve). The vertical scale is in units of 1e-15.
(b) The fraction of the sky covered by stars against the age t of a universe of stars that does not change:
f = 1 - exp(-t / t_cover), with t_cover = lambda / c = 3.8e24 years. At 10 Gyr, f = 2.7e-15; at 13.8 Gyr, 3.7e-15.
The program checks these numbers.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import LAMBDA_LY, LAMBDA_M, T_COVER, covered

AGE = 13.8e9                                  # yr, planck2020
SLOPE = 1e9 / LAMBDA_LY * 1e15                # units of 1e-15 of the Sun's surface per Gly
F_NOW = covered(AGE)

assert abs(LAMBDA_M - 3.56e40) < 0.01e40 and abs(LAMBDA_LY - 3.77e24) < 0.01e24 and T_COVER == LAMBDA_LY
assert abs(F_NOW - 3.66e-15) < 0.01e-15 and abs(covered(1e10) - 2.65e-15) < 0.01e-15
assert abs(SLOPE * 13.8 - F_NOW * 1e15) < 1e-3 and abs(SLOPE * 40 - 10.6) < 0.05
assert abs(covered(T_COVER) - (1 - math.exp(-1))) < 1e-12 and covered(1e26) > 0.9999

ALT = ("Two panels. Left: the light of the sky, in units of a millionth of a billionth of the surface brightness "
       "of the Sun, against the distance out to which shells of stars are added, from 0 to 40 billion "
       "light-years. A dashed straight line rises without end. A solid line follows it to 13.8 billion "
       "light-years, at 3.7 units, and stays flat after that: light from farther away has not had time to arrive. "
       "Right: the fraction of the sky covered by stars, from 0 to 1, against the age of the universe on a log "
       "scale from a thousand to ten to the 26 years. The curve stays at 0 until about ten to the 23 years and "
       "rises to 1 near ten to the 25. The age of our universe, 13.8 billion years, is marked far to the left, "
       "where the fraction is 4 times ten to the minus 15.")


@figure("a1-12-olbers-sum", size=(WIDE, 2.05), aspect="auto", alt=ALT)
def olbers_sum(c):
    f = ph.Frame(c, (0, 40), (0, 12), box=(0, 0, 1.9, 1.6))
    f.axes("", r"B/B_\odot", "", r"10^{-15}", xticks=[0, 10, 20, 30, 40], yticks=[0, 4, 8, 12],
           over=(0.12, 0.1))
    f.curve(lambda r: SLOPE * r, 0, 40, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda r: SLOPE * min(r, 13.8), 0, 40, color="accent", width=style.CURVE, n=400)
    c.path([f(13.8, 0), f(13.8, SLOPE * 13.8)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(14.4, 0.9), "13.8 Gly", pos="right", gap=0, color="muted")
    c.label(f(20, 0), ph.quantity("R", "Gly"), pos="below", gap=13)
    c.text(f(25, SLOPE * 25), "endless", pos="above left", gap=2)
    c.text(f(27, SLOPE * 13.8), "finite age", pos="below", gap=3, color="accent")
    c.text(f(-9, 14.2), "(a)", pos="right", gap=0)

    g = ph.Frame(c, (3, 26), (0, 1), box=(2.6, 0, 4.4, 1.6))
    g.axes("", "f", "", "", xticks=[5, 10, 15, 20, 25], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    lt = np.linspace(3, 26, 600)
    g.curve((lt, [covered(10 ** x) for x in lt]), color="accent", width=style.CURVE)
    x_now, x_cov = math.log10(AGE), math.log10(T_COVER)
    c.path([g(x_now, 0), g(x_now, 0.62)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(g(x_now + 0.4, 0.8), "today", pos="right", gap=0, color="muted")
    c.text(g(x_now + 0.4, 0.66), "13.8 Gyr", pos="right", gap=0, color="muted")
    c.path([g(x_cov, 0), g(x_cov, 1)], color="muted", width=style.CONSTR, dash="dotted")
    c.label(g(x_cov, 0.3), r"t_\mathrm{cover}", pos="left", gap=2, color="muted")
    c.text(g(-0.6, 1.18), "(b)", pos="right", gap=0)
    c.label(g(14.5, 0), ph.quantity(r"\log_{10} t", "yr"), pos="below", gap=13)
