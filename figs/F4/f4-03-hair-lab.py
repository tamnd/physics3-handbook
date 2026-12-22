"""F4, Chapter 3, fig:ftr-hair-lab. The simulated readings of the hair lab and their straight lines.

The readings of the table of sec:ftr-hair-lab (simulated: a hair of 72 um, lambda = 650 nm, a scatter of 0.6 mm, a
centre off by 0.8 mm, rounded to 1 mm). Unweighted least-squares lines y_n = a + b n give b = 13.615 mm with the
standard uncertainty 0.027 mm and a = 0.75 mm at 1.500 m, and b = 22.626 mm with 0.044 mm and a = 0.58 mm at 2.500 m;
the scatter about the lines is 0.36 mm and 0.59 mm (all asserted). d = lambda L/b = 71.82 um at 2.500 m and 71.61 um
at 1.500 m (asserted). (a) y_n against n with the lines: 1.500 m (ink, open circles), 2.500 m (accent, dots).
(b) The residuals, with the same marks, the 2.500 m set moved 0.15 to the right; the grey band is +-0.5 mm.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NS = np.array([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6], float)
Y15 = np.array([-81, -67, -54, -40, -27, -13, 15, 28, 42, 55, 69, 82], float)
Y25 = np.array([-136, -112, -89, -67, -45, -23, 23, 46, 69, 91, 114, 136], float)
F15, F25 = ph.linear_fit(NS, Y15), ph.linear_fit(NS, Y25)
assert round(F15.slope, 3) == 13.615 and round(F15.slope_err, 3) == 0.027 and round(F15.intercept, 2) == 0.75
assert round(F25.slope, 3) == 22.626 and round(F25.slope_err, 3) == 0.044 and round(F25.intercept, 2) == 0.58
assert round(math.sqrt(F15.chi2 / 10), 2) == 0.36 and round(math.sqrt(F25.chi2 / 10), 2) == 0.59
assert round(650e-9 * 2.5 / (F25.slope * 1e-3) * 1e6, 2) == 71.82
assert round(650e-9 * 1.5 / (F15.slope * 1e-3) * 1e6, 2) == 71.61
R15, R25 = Y15 - F15(NS), Y25 - F25(NS)
assert max(abs(R15).max(), abs(R25).max()) < 1.2

ALT = ("(a) A graph of the place of each dark spot against its order from minus 6 to 6: open circles at 1.5 metres "
       "lie on a dark straight line from about minus 80 to 80 millimetres, and coloured dots at 2.5 metres on a "
       "steeper coloured line from about minus 136 to 136 millimetres. (b) The residuals against the order, all "
       "within about 1 millimetre of zero, scattered on both sides of a grey band of plus and minus half a "
       "millimetre.")


@figure("f4-03-hair-lab", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def hair_lab(a, b):
    f = ph.Frame(a, (-7, 7), (-150, 150), box=(0, 0, 2.3, 1.6))
    f.axes("n", "y_n", "", "mm", xticks=[-6, -3, 0, 3, 6], yticks=[-150, -100, -50, 0, 50, 100, 150],
           yticklabels=["", "-100", "", "0", "", "100", ""], grid=False, xat=-150, yat=-7)
    a.path([f(-7, 0.0), f(7, 0.0)], color="muted", width=style.GRID)
    a.path([f(0.0, -150), f(0.0, 150)], color="muted", width=style.GRID)
    f.curve((np.array([-6.5, 6.5]), F15(np.array([-6.5, 6.5]))), color="ink", width=style.CTRL)
    f.curve((np.array([-6.5, 6.5]), F25(np.array([-6.5, 6.5]))), color="accent", width=style.CTRL)
    for x, y in zip(NS, Y15, strict=True):
        f.point(x, y, r=1.6, hollow=True)
    for x, y in zip(NS, Y25, strict=True):
        f.point(x, y, r=1.6, color="accent")
    a.caption = "the dark spots"

    g = ph.Frame(b, (-7, 7), (-1.5, 1.5), box=(0, 0, 2.3, 1.6))
    g.axes("n", "y_n - a - bn", "", "mm", xticks=[-6, -3, 0, 3, 6], yticks=[-1, -0.5, 0, 0.5, 1], grid=False,
           xat=-1.5, yat=-7)
    b.region([tuple(g(-7, -0.5)), tuple(g(7, -0.5)), tuple(g(7, 0.5)), tuple(g(-7, 0.5))], color="muted", k=0.85)
    for x, y in zip(NS, R15, strict=True):
        g.point(x, y, r=1.6, hollow=True)
    for x, y in zip(NS, R25, strict=True):
        g.point(x + 0.15, y, r=1.6, color="accent")
    b.caption = "the residuals"
