"""Q3, Chapter 1, fig:sym-ring. The six symmetries of a ring of three equal atoms.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import act, polar  # noqa: E402

PLACE = [polar(1.0, t) for t in (90, 210, 330)]
R = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
MIRROR = {3: ((0, 1, 0), (1, 0, 0), (0, 0, 1)), 1: ((1, 0, 0), (0, 0, 1), (0, 1, 0)), 2: ((0, 0, 1), (0, 1, 0), (1, 0, 0))}
NOW = (1, 2, 3)
ALL = [(NOW, None, "as it was"), (act(R, NOW), None, "turned by 120°"), (act(R, act(R, NOW)), None, "turned by 240°")]
ALL += [(act(MIRROR[k], NOW), k, "mirror") for k in (1, 2, 3)]
assert len({s for s, _, _ in ALL}) == 6 and act(R, act(MIRROR[3], NOW)) == act(MIRROR[2], NOW)
assert act(MIRROR[3], act(R, NOW)) == act(MIRROR[1], NOW) and act(R, NOW) == (3, 1, 2)
ALT = ("Six triangles in two rows. Each has a numbered atom at each corner. The upper row: 1 at the top, 2 at the lower left and 3 at the lower "
       "right. Then 3 at the top, 1 lower left, 2 lower right. Then 2 at the top, 3 lower left, 1 lower right. The lower row: three triangles with a dashed "
       "line through one corner. The atom on the line has kept its place, and the other two are exchanged. The first line runs through the "
       "top, the second one through the lower left corner, the third one through the lower right corner.")


@figure("q3-01-ring", size=(FULL, 3.5), alt=ALT)
def ring(c):
    for i, (order, k, words) in enumerate(ALL):
        x0, y0 = 3.9 * (i % 3), -3.2 * (i // 3)
        at = [(x0 + p[0], y0 + p[1]) for p in PLACE]
        for p, q in zip(at, at[1:] + at[:1], strict=True):
            c.segment(p, q, color="ink", width=style.CTRL)
        if k:
            d = PLACE[k - 1]
            c.segment((x0 - 0.95 * d[0], y0 - 0.95 * d[1]), (x0 + 1.55 * d[0], y0 + 1.55 * d[1]), color="accent", width=style.CTRL, dash="dashed")
        for p, n in zip(at, order, strict=True):
            c.circle(p, 0.3, color="ink", width=style.CTRL, fill="light" if n == 1 else "white")
            c.label(p, str(n), pos="center", size="footnotesize")
        c.text((x0, y0 - 1.1), words, pos="center", size="footnotesize")
    c.view(-1.7, 9.5, -4.6, 1.5)
