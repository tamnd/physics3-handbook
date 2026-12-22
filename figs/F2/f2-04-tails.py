"""F2, Chapter 4, fig:dis-tails. The probability of a reading more than k standard deviations from the mean, on a
logarithmic axis, for k from 0 to 5: Gaussian (erfc), rectangular (1 - k/sqrt 3 for k < sqrt 3, then 0) and a
Student t with three degrees of freedom scaled to unit standard deviation (closed form). The numbers of the caption
are asserted: 0.32 and 5.7e-7 for the Gaussian at k = 1 and 5; 0.014 and 0.0032 for the t at k = 3 and 5."""

import math

import numpy as np

from _f2_04 import logticks

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def gauss_tail(k):
    return math.erfc(k / math.sqrt(2))


def rect_tail(k):
    return max(0.0, 1 - k / math.sqrt(3))


def t3_tail(k):
    a = k                      # t3 scaled to unit sd: t = sqrt(3) k, and t/sqrt(3) = k
    return 1 - (2 / math.pi) * (a / (1 + a * a) + math.atan(a))


assert round(gauss_tail(1), 2) == 0.32 and f"{gauss_tail(5):.1e}" == "5.7e-07"
assert round(t3_tail(3), 3) == 0.014 and round(t3_tail(5), 4) == 0.0032
assert abs(t3_tail(0) - 1) < 1e-12

ALT = ("A graph of the probability of a reading beyond k standard deviations, on a logarithmic axis from 10^-7 to 1, "
       "against k from 0 to 5. Three curves start at 1 at k = 0. The dashed rectangular curve stays close to the "
       "others and drops straight down at k = 1.73. The Gaussian curve bends steeply down to below 10^-6 at k = 5. "
       "The curve labelled t with three degrees of freedom falls slowly, to about 0.003 at k = 5.")


@figure("f2-04-tails", size=(WIDE, 2.3), alt=ALT)
def tails(c):
    f = ph.Frame(c, (0, 5), (-7, 0), box=(0, 0, 3.6, 2.0))
    f.axes("k", "P", "", "", xticks=range(6), yticks=[], grid=False, over=0.12)
    logticks(c, f, (1e-7, 1e-5, 1e-3, 1e-1), "y", fmt=lambda t: f"10^{{{int(round(math.log10(t)))}}}")
    ks = np.linspace(0, 5, 301)
    f.curve((ks, [math.log10(gauss_tail(k)) for k in ks]), color="series2", width=style.CURVE)
    kr = np.linspace(0, math.sqrt(3) - 1e-4, 200)
    f.curve((kr, [max(-7.0, math.log10(rect_tail(k))) for k in kr]), color="series3", width=style.CURVE,
            dash="dashed")
    c.segment(f(kr[-1], math.log10(rect_tail(kr[-1]))), f(kr[-1], -7), color="series3", width=style.CURVE,
              dash="dashed")
    f.curve((ks, [math.log10(t3_tail(k)) for k in ks]), color="series1", width=style.CURVE)
    c.label(f(3.6, math.log10(gauss_tail(3.6))), r"\text{Gaussian}", pos="left", gap=4)
    c.label(f(1.68, -3.0), r"\text{rectangular}", pos="left", gap=2)
    c.label(f(4.0, math.log10(t3_tail(4.0))), r"t,\ \nu = 3", pos="above", gap=4)
