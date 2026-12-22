"""Q1, Chapter 1, fig:cri-misc-colour. The shape of the spectrum of a hot body in the visible (the law of
Chapter 3, planck_lambda of _q1_01) at 1000, 1500, 3000 and 5800 K, each divided by its value at 700 nm, on a log
scale.

The program checks the numbers of the text: the ratio of 650 nm to 450 nm is about 3000 at 1000 K and 4.2 at
3000 K, and the 5800 K curve is about 1.2 at 450 nm.
"""

import math

from _q1_01 import planck_lambda

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TS = (1000, 1500, 3000, 5800)
LAB_AT = {1000: (560.0, "below right"), 1500: (445.0, "below right"), 3000: (430.0, "above"),
          5800: (430.0, "above")}


def rel(lam_nm: float, t: float) -> float:
    return planck_lambda(lam_nm * 1e-9, t) / planck_lambda(700e-9, t)


assert round(rel(650, 1000) / rel(450, 1000), -2) == 3000
assert f"{rel(650, 3000) / rel(450, 3000):.1f}" == "4.2"
assert 1.2 < rel(450, 5800) < 1.3 and rel(400, 1000) > 1e-6

ALT = ("A plot of the brightness of a hot body per unit wavelength, divided by its value at 700 nm, on a log scale "
       "from 0.000001 to 10, against the wavelength from 400 to 700 nm. Four curves for 1000, 1500, 3000 and "
       "5800 K all span the whole range. The 1000 K curve rises steeply from about 0.000003 at 400 nm to 1 at "
       "700 nm; the 3000 K curve rises gently; the 5800 K curve lies a little above 1, at about 1.2 at "
       "450 nm.")


@figure("q1-01-misc-colour", size=(WIDE, 2.5), alt=ALT)
def misc_colour(c):
    g = ph.Frame(c, (400, 700), (-6, 1), box=(0, 0, 6.2, 2.8))
    g.axes(r"\lambda", r"B_\lambda/B_\lambda(700\ \mathrm{nm})", "nm", "", xticks=[400, 500, 600, 700],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    colors = ("series1", "series2", "series3", "series4")
    for t, col in zip(TS, colors):
        g.curve(lambda x, t=t: math.log10(rel(x, t)), 400, 700, color=col)
    for t, col in zip(TS, colors):
        x, pos = LAB_AT[t]
        c.label(g(x, math.log10(rel(x, t))), rf"{t}\ \mathrm{{K}}", pos=pos, size="footnotesize", color=col)
