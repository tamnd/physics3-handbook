"""F2, Chapter 4, fig:dis-gaussian-bands. (a) The standard Gaussian density with the bands within 1, 2 and 3 standard
deviations shaded from dark to light, labelled with their areas 0.683, 0.954 and 0.997 (computed from erf and
asserted). (b) Gaussians of one mean with the standard deviations sigma, 2 sigma and sigma/2."""

import math

from _f2_04 import Phi, phi

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AREAS = [2 * Phi(k) - 1 for k in (1, 2, 3)]
assert [round(x, 3) for x in AREAS] == [0.683, 0.954, 0.997]

ALT = ("Two panels. (a) A bell curve against z from -4 to 4. The region under it between -1 and 1 is shaded dark, "
       "between -2 and 2 lighter, and between -3 and 3 lightest. Labels give the areas 0.683, 0.954 and 0.997. "
       "(b) Three bell curves with one centre: a tall narrow one labelled sigma/2, a middle one labelled sigma, and "
       "a low wide one labelled 2 sigma.")


@figure("f2-04-gaussian-bands", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def bands(a, b):
    f = ph.Frame(a, (-4, 4), (0, 0.45), box=(0, 0, 2.6, 1.6))
    f.axes("z", "", "", "", xticks=range(-3, 4), yticks=[], grid=False, over=0.1)
    for k, shade in ((3, 0.85), (2, 0.7), (1, 0.5)):
        xs = [-k + 2 * k * i / 120 for i in range(121)]
        c = [f(-k, 0)] + [f(x, phi(x)) for x in xs] + [f(k, 0)]
        a.region(c, color="series2", k=shade)
    f.curve(phi, -4, 4, color="series2", width=style.CURVE)
    a.label(f(0, 0.17), "0.683", pos="center")
    a.label(f(-2.9, 0.2), "0.954", pos="center")
    a.segment(f(-1.5, 0.06), f(-2.6, 0.17), color="ink", width=0.4)
    a.label(f(3.0, 0.15), "0.997", pos="center")
    a.segment(f(2.4, 0.012), f(2.85, 0.12), color="ink", width=0.4)
    a.caption = "bands"
    g = ph.Frame(b, (-4, 4), (0, 0.85), box=(0, 0, 2.6, 1.6))
    g.axes("x - \\mu", "", "", "", xticks=(-4, -2, 0, 2, 4), yticks=[], xticklabels=(r"-4\sigma", r"-2\sigma", "0",
           r"2\sigma", r"4\sigma"), grid=False, over=0.1)
    for s, lab, col, at in ((0.5, r"\sigma/2", "series1", 0.56), (1, r"\sigma", "series2", 0.62),
                            (2, r"2\sigma", "series3", 0.7)):
        g.curve(lambda x, s=s: phi(x / s) / s, -4, 4, color=col, width=style.CURVE, label=lab, at=at,
                pos="above right")
    b.caption = "three widths"
