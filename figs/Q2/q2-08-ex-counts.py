"""Q2, Chapter 8, fig:hyd-ex-counts. Simulated counts of the distance, 2000 for each of the states 2s, 3d and 3p.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import throw  # noqa: E402

CASES = [(2, 0, 0.5, 16, 200, 10), (3, 2, 1.0, 28, 240, 14), (3, 1, 1.0, 28, 240, 12)]
SHOW = []
for n, l, wide, end, top, seed in CASES:
    bars = [0] * 130
    for r in throw(n, l, 2000, seed):
        bars[int(r / wide)] += 1
    SHOW.append(bars[:int(end / wide)])
assert SHOW[0][3] + SHOW[0][4] < 12 and SHOW[2][5] < 12 and SHOW[1][0] + SHOW[1][1] < 4
assert all(max(b) < c[4] for b, c in zip(SHOW, CASES))
ALT = ("Three bar charts of counts against the distance. a, from 0 to 16 a: a small group of bars up to 1.5, almost none around 2, and a large group with its top at 5. "
       "b, from 0 to 28 a: a single group that begins at 2 and has its top at 9. c, from 0 to 28 a: a small group with its top at 3, almost none at 6, and a large "
       "group with its top at 12.")


@figure("q2-08-ex-counts", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def counts(*panels):
    for p, bars, (n, l, wide, end, top, _) in zip(panels, SHOW, CASES):
        p.view(-0.8, 4.2, -0.65, 4.1)
        g = ph.Frame(p, (0, end), (0, top), box=(0, 0, 3.75, 3.3))
        g.axes("r/a", "N" if p is panels[0] else "", "", "", xticks=[4 * i for i in range(end // 4 + 1)], yticks=[100, 200], over=(0.25, 0.3),
               xticklabels=[str(4 * i) if end == 16 or i % 2 == 0 else "" for i in range(end // 4 + 1)], grid=False)
        for i, k in enumerate(bars):
            if k:
                p.polygon([g(i * wide, 0), g((i + 1) * wide, 0), g((i + 1) * wide, k), g(i * wide, k)], color="ink", width=0.4, fill="accent!45")
        p.caption = ""
