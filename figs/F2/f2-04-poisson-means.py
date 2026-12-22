"""F2, Chapter 4, fig:dis-poisson-means. The Poisson probabilities P(k) = mu^k e^-mu / k! for mu = 1, 4 and 20, as
bars, computed from the formula; beside the bars for mu = 20 the Gaussian of mean 20 and standard deviation
sqrt(20) is dashed. The asserts check the numbers of the text: P(0) = P(1) = 0.368 at mu = 1, and sqrt(20) = 4.5.
"""

import math

from _f2_04 import gauss, hbar, poisson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert round(poisson(0, 1), 3) == round(poisson(1, 1), 3) == 0.368
assert round(math.sqrt(20), 1) == 4.5
PANELS = ((1, 7, 0.4, (0, 2, 4, 6)), (4, 13, 0.2, (0, 4, 8, 12)), (20, 36, 0.1, (5, 10, 20, 30)))
for _mu, _kmax, _top, _ in PANELS:
    assert max(poisson(k, _mu) for k in range(_kmax)) < _top
    assert sum(poisson(k, _mu) for k in range(_kmax)) > 0.99

ALT = ("Three bar charts of probability against the count k. (a) Mean 1: bars for k from 0 to 6, the two tallest "
       "equal at k = 0 and 1, near 0.37, then falling fast. (b) Mean 4: bars for k from 0 to 12, highest at 3 and "
       "4 near 0.2, with a longer tail on the right. (c) Mean 20: bars for k from 5 to 35 forming a nearly "
       "symmetric hump with its top near 0.09 at 19 and 20, and a dashed bell curve that follows the bars closely.")


@figure("f2-04-poisson-means", size=(FULL, 2.0), panels=3, share=False, ratios=(0.8, 1.0, 1.3), alt=ALT)
def poisson_means(a, b, c):
    for cv, (mu, kmax, top, xt), w in zip((a, b, c), PANELS, (1.3, 1.6, 2.1)):
        lo = 3 if mu == 20 else 0
        f = ph.Frame(cv, (lo - 0.8, kmax - 0.2), (0, top), box=(0, 0, w, 1.7))
        yt = (0, 0.2, 0.4) if top == 0.4 else ((0, 0.1, 0.2) if top == 0.2 else (0, 0.05, 0.1))
        f.axes("k", "", "", "", xticks=xt, yticks=yt, grid=False, over=0.1)
        half = 0.36 if mu < 20 else 0.4
        for k in range(lo, kmax):
            hbar(cv, f, k - half, k + half, poisson(k, mu), color="accent")
        if mu == 20:
            f.curve(lambda x: gauss(x, 20, math.sqrt(20)), lo - 0.5, kmax - 0.5, color="ink", width=style.CTRL,
                    dash="dashed")
        cv.caption = f"mean {mu}"
