"""F2, Chapter 8, fig:cmb-chi-square. The chi-square distribution and two observed values (sec:cmb-consistency).

(a) The density of chi-square with 2 degrees of freedom and the value CHI2_3 of the three values of g; the area
beyond it, P_CHI2_3, is shaded. (b) The density with 3 degrees of freedom and the value CHI2_4 of the four values;
the area beyond it is P_CHI2_4, too thin to see, so a label points to it. The asserts check the printed numbers and
that the plotted density agrees with chi2_sf of _f2_08.
"""

import math

from _f2_08 import CHI2_3, CHI2_4, P_CHI2_3, P_CHI2_4, chi2_sf

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LABS = (f"{CHI2_3:.2f}", f"{P_CHI2_3:.2f}", f"{CHI2_4:.2f}", f"{P_CHI2_4:.4f}")
assert LABS == ("1.06", "0.59", "17.05", "0.0007")


def pdf(x, nu):
    """The density of chi-square with nu degrees of freedom."""
    if x <= 0:
        return 0.5 if nu == 2 else 0.0
    return math.exp((nu / 2 - 1) * math.log(x) - x / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2))


# the density integrates to the tail areas of _f2_08 (Simpson's rule on [x, 60])
def tail(x, nu, n=6000):
    h = (60 - x) / n
    s = pdf(x, nu) + pdf(60, nu) + sum((4 if k % 2 else 2) * pdf(x + k * h, nu) for k in range(1, n))
    return s * h / 3


assert abs(tail(CHI2_3, 2) - chi2_sf(CHI2_3, 2)) < 1e-6 and abs(tail(CHI2_4, 3) - chi2_sf(CHI2_4, 3)) < 1e-6

ALT = ("Two panels of a probability density against chi-square. (a) For 2 degrees of freedom, on an axis from 0 to 8: "
       "the curve falls from its highest value at 0. A vertical line at 1.06 is labelled chi-square = 1.06, and the "
       "area under the curve to the right of it is shaded and labelled 0.59. (b) For 3 degrees of freedom, on an axis "
       "from 0 to 20: the curve rises from 0 to a peak near 1 and falls to almost nothing by 12. A vertical line at "
       "17.05, far to the right, is labelled chi-square = 17.05, and a label area 0.0007 points to the curve beyond it.")


def panel(c, nu, xmax, ymax, x_obs, xticks, yticks, pos):
    f = ph.Frame(c, (0, xmax), (0, ymax), box=(0, 0, 2.2, 1.5))
    xs = [x_obs + (xmax - x_obs) * k / 120 for k in range(121)]
    c.region([f(x_obs, 0)] + [f(x, pdf(x, nu)) for x in xs] + [f(xmax, 0)], color="accent", k=0.7)
    f.axes(r"\chi^2", r"\text{density}", "", "", xticks=xticks, yticks=yticks, grid=False, over=0.12)
    f.curve(lambda x: pdf(x, nu), 0, xmax, color="accent", n=300)
    c.segment(f(x_obs, 0), f(x_obs, 0.75 * ymax), color="ink", width=style.CTRL)
    c.label(f(x_obs, 0.75 * ymax), rf"\chi^2 = {x_obs:.2f}", pos=pos, gap=2)
    return f


@figure("f2-08-chi-square", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def chi_square(a, b):
    f = panel(a, 2, 8, 0.55, CHI2_3, (0, 2, 4, 6, 8), (0, 0.25, 0.5), "above right")
    a.label(f(2.6, 0.06), f"{P_CHI2_3:.2f}", pos="center", gap=0)
    a.caption = r"2 degrees of freedom"
    g = panel(b, 3, 20, 0.25, CHI2_4, (0, 5, 10, 15, 20), (0, 0.1, 0.2), "above")
    b.arrow(g(14.5, 0.07), g(17.6, 0.004), color="ink", width=style.CTRL)
    b.label(g(14.5, 0.07), rf"\text{{area}}\ {P_CHI2_4:.4f}", pos="above left", gap=2)
    b.caption = r"3 degrees of freedom"
