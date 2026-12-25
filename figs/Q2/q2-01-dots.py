"""Q2, Chapter 1, fig:wfn-dots. Simulated electrons behind two slits, one dot each: the first 7, 209 and 1004 of one
run of throw() in _q2_01 (rejection sampling of eq:wfn-two-slit over the five central stripes, seed 2013). The heights
of the dots are random and even. These are not measured data; the numbers are those of three pictures of Bach and
others (2013).
"""

import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, "figs/Q2")
from _q2_01 import HALF_RANGE, throw  # noqa: E402

ALT = ("Three square pictures of simulated electrons, one dot for each. The first has 7 dots without order. The "
       "second has 209 dots, which look scattered, with a faint hint of gaps. In the third, with 1004 dots, the dots"
       " stand in five upright stripes, dense in the middle and thinner outside, with nearly empty gaps between "
       "them.")
ALL = throw(1004)


@figure("q2-01-dots", size=(FULL, 2.05), panels=3, share=True, alt=ALT)
def dots(*panels):
    for c, n in zip(panels, (7, 209, 1004)):
        c.polygon([(0, 0), (4, 0), (4, 3.6), (0, 3.6)], color="ink", width=style.AXIS)
        for t, y in ALL[:n]:
            c.point((2 + 2 * t / HALF_RANGE, 0.08 + 3.44 * y), color="ink", r=0.75 if n > 7 else 1.4)
        c.caption = f"{n} electrons"
