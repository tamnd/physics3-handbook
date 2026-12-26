"""Q2, Chapter 1, fig:wfn-dots. Simulated electrons behind two slits, one dot each: the first 7, 209 and 1004 of one
run of throw() in _q2_01 (rejection sampling of eq:wfn-two-slit over the five central stripes, seed 2013). The heights
of the dots are random and even. These are not measured data; the numbers are those of three pictures of Bach and
others (2013).
"""

import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, "figs/Q2")
from _q2_01 import GAP, HALF_RANGE, area, one, part, throw  # noqa: E402

ALT = ("Three square pictures of simulated electrons, one dot for each. The first has 7 dots without order. The "
       "second has 209 dots, which begin to gather in five upright stripes. In the third, with 1004 dots, the "
       "stripes are plain, dense in the middle and thinner outside, with nearly empty gaps between them.")
# The four dark strips together, for the text: 0.0902 of the electrons if the counts add, 0.0015 with the amplitudes.
W = GAP / 20
SAND = 2 * sum(area(one, c * GAP - W, c * GAP + W) for c in (0.5, 1.5)) / area(one, -HALF_RANGE, HALF_RANGE)
DARK = 2 * sum(part(c * GAP - W, c * GAP + W) for c in (0.5, 1.5))
assert (f"{SAND:.4f}", f"{DARK:.4f}") == ("0.0902", "0.0015") and 280 < 25 * SAND / (SAND - DARK) ** 2 < 295
ALL = throw(1004)


@figure("q2-01-dots", size=(FULL, 2.05), panels=3, share=True, alt=ALT)
def dots(*panels):
    for c, n in zip(panels, (7, 209, 1004)):
        c.polygon([(0, 0), (4, 0), (4, 3.6), (0, 3.6)], color="ink", width=style.AXIS)
        for t, y in ALL[:n]:
            c.point((2 + 2 * t / HALF_RANGE, 0.08 + 3.44 * y), color="ink", r=0.75 if n > 7 else 1.4)
        c.caption = f"{n} electrons"
