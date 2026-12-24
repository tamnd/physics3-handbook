"""T1, Chapter 14, fig:stt-hits. The speeds of 2000 molecules that all start with the speed 1, after 1 and 8 hits each.

collide() of _t1_14 picks pairs by lot and throws each pair into a direction by lot, with its energy and its momentum
kept. The bars count the speeds in steps of 0.2. The curve is eq:stt-maxwell-boltzmann with v_rms = 1, times 2000 and
0.2. Asserted: the largest bar of (a) holds 1046 molecules, and after 8 hits the mean speed is 0.92.
"""

import math

from _t1_14 import bars, collide, mb

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

W = 0.2
RUNS = [collide(1), collide(8)]


def count(vs):
    n = [0] * 14
    for v in vs:
        n[min(13, int(v / W + 1e-9))] += 1
    return n


H = [count(r) for r in RUNS]
assert max(H[0]) == 1046 and H[1][:6] == [24, 138, 254, 370, 393, 356] and round(sum(RUNS[1]) / 2000, 2) == 0.92
A = math.sqrt(1.5)              # 1/v_p in units of 1/v_rms

ALT = ("Two bar charts of the number of molecules against the speed from 0 to 2.4. (a) After one hit for each "
       "molecule: a bar of 1046 at the starting speed 1 stands far above the others, which are below 320. (b) After"
       " eight hits: the bars rise from 24 to 393 near the speed 0.9 and fall to nothing near 2.4, and they follow "
       "a smooth curve.")


@figure("t1-14-hits", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def hits(a, b):
    for c, n, top, yt, cap in ((a, H[0], 1100, [0, 250, 500, 750, 1000], "one hit for each"),
                               (b, H[1], 440, [0, 100, 200, 300, 400], "eight hits for each")):
        f = ph.Frame(c, (0, 2.6), (0, top), box=(0, 0, 2.1, 1.75))
        f.axes("v", "", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=yt, over=(0.08, 0.1))
        c.text(f(0, top), "molecules", pos="above right", gap=5)
        bars(c, f, [W * (k + 0.5) for k in range(13)], n, W, k=0.6)
        f.curve(lambda v: 2000 * W * A * mb(A * v), 0, 2.6, color="ink")
        c.caption = cap
