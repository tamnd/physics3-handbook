"""F2, Chapter 4, fig:dis-rutherford. The counts of Rutherford and Geiger (1910), the data set rutherford-geiger-1910.

(a) The number of intervals of 7.5 s with k alpha particles, k = 0 to 14, as bars, and the Poisson prediction
2608 P(k) with the mean 10 097 / 2608 = 3.8715, as dots. (b) For k = 0 to 11, the difference between the counted and
the predicted number in units of the root of the prediction, with the band from -2 to 2 shaded. The asserts check
the numbers of the text: every difference but one is 1.2 or less in size, and the largest is -2.8 at k = 8.
"""

import math

from _f2_04 import RUTH_MEAN, RUTH_N, RUTHERFORD, hbar, poisson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PRED = [RUTH_N * poisson(k, RUTH_MEAN) for k in range(15)]
Z = [(RUTHERFORD[k] - PRED[k]) / math.sqrt(PRED[k]) for k in range(12)]
assert sum(k * n for k, n in enumerate(RUTHERFORD)) == 10_097
assert [round(p, 1) for p in PRED[:12]] == [54.3, 210.3, 407.1, 525.3, 508.4, 393.7, 254.0, 140.5, 68.0, 29.2,
                                             11.3, 4.0]
assert round(Z[8], 1) == -2.8 and round(sorted(abs(z) for z in Z)[-2], 1) <= 1.2

ALT = ("Two panels. (a) Bars of the number of intervals against the count k from 0 to 14, rising to about 530 at k "
       "= 3 and 4 and falling to near zero by k = 11, with a dot on or near the top of each bar. (b) Points of the "
       "difference in standard deviations against k from 0 to 11, inside a shaded band from -2 to 2, except the "
       "point at k = 8, near -2.8, below the band.")


@figure("f2-04-rutherford", size=(FULL, 2.2), panels=2, share=False, ratios=(1.15, 1.0), alt=ALT)
def rutherford(a, b):
    f = ph.Frame(a, (-0.7, 14.7), (0, 600), box=(0, 0, 2.6, 1.8))
    f.axes("k", "", "", "", xticks=(0, 2, 4, 6, 8, 10, 12, 14), yticks=(0, 200, 400, 600), grid=False, over=0.1)
    for k, n in enumerate(RUTHERFORD):
        if n:
            hbar(a, f, k - 0.38, k + 0.38, n, color="accent", k=0.6)
    for k, p in enumerate(PRED):
        a.point(f(k, p), r=1.5, color="ink")
    a.caption = "intervals with k particles"
    g = ph.Frame(b, (-0.7, 11.7), (-3.4, 3.4), box=(0, 0, 2.2, 1.8))
    g.axes("k", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(-3, -2, -1, 0, 1, 2, 3), grid=False, over=0.1,
           xat=-3.4)
    b.region([g(-0.7, -2), g(11.7, -2), g(11.7, 2), g(-0.7, 2)], color="muted", k=0.8)
    b.segment(g(-0.7, 0), g(11.7, 0), color="muted", width=style.AXIS)
    for k, z in enumerate(Z):
        b.point(g(k, z), r=1.6, color="accent")
    b.caption = "difference in standard deviations"
