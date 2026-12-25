"""Q2, Chapter 1, fig:wfn-histogram. The counts of 6235 simulated electrons in 50 strips, each a tenth of a stripe wide,
with the expected count N p of each strip and the band N p plus and minus sqrt(N p (1 - p)) (eq:wfn-scatter).

The electrons are throw(6235) of _q2_01, seed 2013; they are not measured data. Asserted: between 30 and 38 of the 50
bars lie inside the band, which is what the text calls two thirds.
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import GAP, HALF_RANGE, part, throw  # noqa: E402

ALT = ("A bar chart of 50 narrow bars, the counts of simulated electrons in strips across five stripes. The bars "
       "rise to about 340 in the middle stripe, 285 in the two beside it and 165 in the outer two, and fall to a few"
       " counts in between. A smooth curve with a narrow band around it follows the tops of the bars. About a third "
       "of the bars end a little above or below the band.")
N, W = 6235, GAP / 10
COUNT = [0] * 50
for t, _ in throw(N):
    COUNT[min(49, int((t + HALF_RANGE) / W))] += 1
MEAN = [N * part(-HALF_RANGE + k * W, -HALF_RANGE + (k + 1) * W) for k in range(50)]
SIG = [math.sqrt(m * (1 - m / N)) for m in MEAN]
INSIDE = sum(abs(n - m) <= s for n, m, s in zip(COUNT, MEAN, SIG))
assert 30 <= INSIDE <= 38, INSIDE
assert abs(sum(MEAN) - N) < 1


@figure("q2-01-histogram", size=(FULL, 2.7), alt=ALT)
def histogram(c):
    g = ph.Frame(c, (-HALF_RANGE, HALF_RANGE), (0, 400), box=(0, 0, 9.6, 3.9))
    mids = [-HALF_RANGE + (k + 0.5) * W for k in range(50)]

    def smooth(t):
        return N * part(t - W / 2, t + W / 2)
    xs = [mids[0] + k * (mids[-1] - mids[0]) / 294 for k in range(295)]
    ys = [smooth(t) for t in xs]
    band = [math.sqrt(max(y, 0) * (1 - y / N)) for y in ys]
    for k, n in enumerate(COUNT):
        x = -HALF_RANGE + k * W
        c.polygon([g(x, 0), g(x, n), g(x + W, n), g(x + W, 0)], fill="series1!30", color="white", width=style.CONSTR)
    c.region([g(x, y + s) for x, y, s in zip(xs, ys, band)] + [g(x, max(0, y - s)) for x, y, s in
             reversed(list(zip(xs, ys, band)))], color="series2", k=0.55)
    g.curve((xs, ys), color="series2", width=style.VECTOR)
    g.axes(r"\theta", "n", "mrad", "", xticks=[-0.4, -0.2, 0, 0.2, 0.4], yticks=[0, 100, 200, 300, 400],
           over=(0.03, 0.1))
