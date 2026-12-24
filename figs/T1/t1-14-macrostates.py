"""T1, Chapter 14, fig:stt-macrostates. The chance of each share of heads for 4, 20 and 100 coins.

Each panel is scaled to its own highest bar. Asserted: the highest chances are 0.375, 0.176 and 0.0796, and 40 to 60
heads of 100 have the chance 0.965.
"""

from _t1_14 import bars, ways

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

P = {n: [ways(n, k) / 2 ** n for k in range(n + 1)] for n in (4, 20, 100)}
assert [round(max(P[n]), 4) for n in P] == [0.375, 0.1762, 0.0796]
assert round(sum(P[100][40:61]), 3) == 0.965

ALT = ("Three bar charts of the chance against the share of heads from 0 to 1. (a) Four coins: five wide bars, with"
       " 0.375 at one half and 0.06 at both ends. (b) Twenty coins: a hill with 0.18 at its top, and nothing to see"
       " below 0.2 or above 0.8. (c) One hundred coins: a narrow hill with 0.08 at its top that lies between 0.35 "
       "and 0.65.")


@figure("t1-14-macrostates", size=(FULL, 2.2), panels=3, cols=3, share=False, alt=ALT)
def macrostates(*cs):
    for c, (n, top, yt) in zip(cs, ((4, 0.4, [0, 0.1, 0.2, 0.3, 0.4]), (20, 0.2, [0, 0.05, 0.10, 0.15, 0.20]),
                                    (100, 0.09, [0, 0.02, 0.04, 0.06, 0.08]))):
        f = ph.Frame(c, (-0.13, 1.13), (0, top), box=(0, 0, 1.5, 1.6))
        f.axes("n/N", "P", "", "", xticks=[0, 0.5, 1], yticks=yt, over=(0.15, 0.12))
        bars(c, f, [k / n for k in range(n + 1)], P[n], 0.8 / n if n < 50 else 0.0085)
        c.caption = {4: "4 coins", 20: "20 coins", 100: "100 coins"}[n]
