"""F2, Chapter 6, fig:prp-power-rule. The power rule, u_r(x^p) = |p| u_r(x), as a slope on log-log axes.

(a) y = x^p for p = 1/2, 1 and 2 from x = 0.5 to 2, both axes logarithmic and of equal scale per decade, so that each
line has the slope p. A grey band of +-5 percent about x = 1 rises from the axis to the lines, and each line turns it
into a band of y, +-2.5, +-5 and +-10 percent, drawn from the line across to the y axis in the colour of the line.
(b) The relative uncertainty of x^p against p from -3 to 3 for u_r(x) = 1 percent: the V of |p| percent. The asserts
check the printed percentages to first order and that the band of y is the band of x raised to p.
"""

import math

from _f2_03 import logticks

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PS = ((0.5, "1/2", "series1"), (1.0, "1", "series2"), (2.0, "2", "series3"))
RX = 0.05
for _p, _n, _c in PS:
    _r = _p * RX
    assert f"{100 * _r:g}" in ("2.5", "5", "10")
    # the exact band of y, (1 +- RX)^p, agrees with +-p RX to within an eighth of it
    assert abs((1 + RX) ** _p - 1 - _r) < _r / 8 and abs(1 - (1 - RX) ** _p - _r) < _r / 8

ALT = ("Two graphs. (a) Log-log axes, x from 0.5 to 2 and y from 0.25 to 4, with three straight lines through the "
       "point x = 1, y = 1: p = 1/2, the flattest, labelled plus or minus 2.5 percent; p = 1, labelled plus or minus "
       "5 percent; and p = 2, the steepest, labelled plus or minus 10 percent. A grey band of x around 1 rises to "
       "the lines, and three nested coloured bands of y run from the lines to the y axis, the narrowest for p = 1/2 "
       "and the widest for p = 2. (b) The relative uncertainty in percent, from 0 to 3, against p from -3 to 3: two "
       "straight lines meet at 0 at p = 0 and rise to 3 at p = -3 and at p = 3, a V.")

LX, LY = math.log10(2), math.log10(4)


@figure("f2-06-power-rule", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.2), alt=ALT)
def power_rule(a, b):
    f = ph.Frame(a, (-LX, LX), (-LY, LY), box=(0, 0, 1.05, 2.1))
    f.axes("x", "y", "", "", xticks=[], yticks=[], grid=False, over=0.12)
    logticks(a, f, (0.5, 1, 2), "x")
    logticks(a, f, (0.25, 0.5, 1, 2, 4), "y")
    lx0, lx1 = math.log10(1 - RX), math.log10(1 + RX)
    top = max(p for p, _, _ in PS)
    a.region([f(lx0, -LY), f(lx1, -LY), f(lx1, top * lx1), f(lx0, top * lx0)], color="ink", k=0.85)
    for p, name, col in sorted(PS, key=lambda t: -t[0]):
        y0, y1 = math.log10((1 - RX) ** p), math.log10((1 + RX) ** p)
        a.polygon([f(-LX, y0), f(lx0, y0), f(lx1, y1), f(-LX, y1)], color=None, fill=tint(col, 0.45))
    for p, name, col in PS:
        pts = f.curve(lambda x, p=p: p * x, -LX, LX, color=col, width=style.CURVE)
        a.label(pts[-1], rf"p = {name},\ \pm {100 * p * RX:g}\%", pos="right", color=col, gap=3)
    a.caption = "three powers"

    g = ph.Frame(b, (-3, 3), (0, 3.2), box=(0, 0, 2.2, 1.8))
    g.axes("p", r"u_\mathrm{r}(x^p)", "", r"\%", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 1, 2, 3), grid=False,
           over=0.12, yat=-3)
    g.curve(lambda p: abs(p), -3, 3, color="ink", width=style.CURVE, n=600)
    b.caption = "the relative uncertainty"
