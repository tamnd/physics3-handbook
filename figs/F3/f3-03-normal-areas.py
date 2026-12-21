"""F3, Chapter 3, fig:itg-normal-areas. The normal distribution and its areas within 1, 2 and 3 sigma.

The areas are erf(k/sqrt 2) = 68.27, 95.45 and 99.73 percent for k = 1, 2, 3 (asserted), the values of the text.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PCT = (68.27, 95.45, 99.73)
for k, p in zip((1, 2, 3), PCT, strict=True):
    assert abs(100 * math.erf(k / math.sqrt(2)) - p) < 0.005

ALT = ("A bell curve, the normal distribution, against x from mu minus 4 sigma to mu plus 4 sigma, with ticks at mu "
       "and at one, two and three sigma on each side. The area under it is shaded in three bands, darkest within "
       "one sigma of the mean, lighter out to two sigma, and lightest out to three sigma. Under the axis, three "
       "double arrows span the bands, labelled 68.27 percent, 95.45 percent and 99.73 percent.")


@figure("f3-03-normal-areas", size=(FULL, 2.4), alt=ALT)
def normal(c):
    f = ph.Frame(c, (-4, 4), (0, 0.45), box=(0, 0, 4.4, 1.3))
    f.axes("x", "p", "", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[], grid=False,
           xticklabels=["\\mu-3\\sigma", "\\mu-2\\sigma", "\\mu-\\sigma", "\\mu", "\\mu+\\sigma", "\\mu+2\\sigma",
                        "\\mu+3\\sigma"])
    p = lambda u: math.exp(-u * u / 2) / math.sqrt(2 * math.pi)  # noqa: E731
    for k, tint_k in ((3, 0.9), (2, 0.8), (1, style.REGION_STRONG)):
        c.region([f(-k, 0), *f.fn(p, -k, k, 200), f(k, 0)], k=tint_k)
    f.curve(p, -4, 4)
    for k, pct in zip((1, 2, 3), PCT, strict=True):
        y = -0.03 - 0.065 * k
        c.segment(f(-k, y), f(k, y), color="ink", width=style.CTRL, arrow="<->")
        c.label(f(0, y), f"{pct:.2f}\\%", pos="center", halo=True)
