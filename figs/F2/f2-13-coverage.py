"""F2, Chapter 13, fig:rpt-coverage. The density of Student's t with four degrees of freedom and the Gaussian density.

The area under the t density between -2 and 2 is shaded: it holds 0.884 of the probability, where the Gaussian holds
0.954. The moving figure interactive/rpt-coverage lets the reader set k and nu.
"""

import math

from _f2_13 import P2_T4, P_NORMAL

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NU, K = 4, 2.0
assert f"{P2_T4:.3f}" == "0.884" and f"{P_NORMAL[1]:.3f}" == "0.954"


def t_pdf(x, nu=NU):
    lc = math.lgamma((nu + 1) / 2) - math.lgamma(nu / 2) - 0.5 * math.log(nu * math.pi)
    return math.exp(lc - (nu + 1) / 2 * math.log(1 + x * x / nu))


def n_pdf(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


ALT = ("Two bell-shaped curves over a horizontal axis marked -4 to 4. The solid coloured curve, labelled t with "
       "nu = 4, peaks near 0.37 and has wider tails. The dashed grey curve, labelled normal, peaks near 0.40. "
       "The area under the solid curve between -2 and 2 is shaded and labelled p = 0.884. A label beside the "
       "dashed curve gives 0.954 for the normal curve between the same limits.")


@figure("f2-13-coverage", size=(FULL, 2.3), aspect="auto", alt=ALT)
def coverage(c):
    f = ph.Frame(c, (-5, 5), (0, 0.44), box=(0, 0, 4.4, 1.9))
    xs = [-K + 2 * K * i / 120 for i in range(121)]
    c.region([f(-K, 0)] + [f(x, t_pdf(x)) for x in xs] + [f(K, 0)], color="accent")
    f.axes("x", "", "", "", xticks=(-4, -2, 0, 2, 4), yticks=(0, 0.2, 0.4), grid=False, over=0.1)
    f.curve(n_pdf, -5, 5, color="muted", width=style.CURVE, dash="dashed")
    f.curve(t_pdf, -5, 5, color="accent", width=style.CURVE)
    c.label(f(0, 0.12), r"p = 0.884", pos="center")
    c.label(f(1.25, n_pdf(1.25)), r"\text{normal: } 0.954", pos="right")
    c.label(f(-2.6, t_pdf(-2.6)), r"t,\ \nu = 4", pos="above left", color="accent")
