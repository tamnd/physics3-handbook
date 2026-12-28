"""Q2, Chapter 2, fig:sst-ex-sketches. Four drawings of the third state in a box with a raised right half: equal waves,
a state with three nodes, the computed state 3, and its mirror image (exr:sst-sketches). The box is 1 nm wide, the
step 3 eV high, and E_3 lies above it (asserted).
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box, grid, level, nodes  # noqa: E402

XS = grid(0, 1, 1000)
E3, THIRD = level(lambda x: 3.0 if x > 0.5 else 0.0, 3, XS)
E4, FOURTH = level(lambda x: 3.0 if x > 0.5 else 0.0, 4, XS)
assert E3 > 3 and (nodes(THIRD), nodes(FOURTH)) == (2, 3)
ALT = ("Four panels, each with a box, a grey block on the floor of the right half and a wave. Panel a: three equal "
       "bumps. Panel b: four bumps. Panel c: three bumps, the right one wider and higher than the left one. Panel d: "
       "the mirror image of panel c, with the wide and high bump on the left.")
DRAWN = [[box(3, x) for x in XS], FOURTH, THIRD, THIRD[::-1]]


@figure("q2-02-ex-sketches", size=(FULL, 1.6), panels=4, share=True, alt=ALT)
def ex_sketches(*panels):
    for c, ys in zip(panels, DRAWN):
        g = ph.Frame(c, (0, 1), (-2.9, 2), box=(0, 0, 2.8, 2.4))
        c.region([g(0.5, -2.9), g(1, -2.9), g(1, -2.1), g(0.5, -2.1)], color="muted", k=0.6)
        c.path([g(0, 2), g(0, -2.9), g(1, -2.9), g(1, 2)], color="ink", width=style.VECTOR)
        c.segment(g(0, 0), g(1, 0), color="muted", width=style.CTRL, dash="dashed")
        sign = 1 if ys[20] > 0 else -1
        g.curve((XS[::4], [sign * y for y in ys[::4]]), color="accent")
