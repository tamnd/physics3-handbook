"""F6, Chapter 2, fig:lik-opening. The 28 events of four leptons from 110 to 150 GeV, one by one and in bins.

Each short line under the bars is one event of data/F6/cms-higgs4l; the bars count them in bins of 2 GeV. The 13
events from 120 to 130 GeV are drawn in the accent. The question of the chapter is which mass of a peak makes these
events most probable.
"""

from _f6_02 import MS, hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EV = [m for m in MS if 110 <= m < 150]
BINS = [(110 + 2 * i, sum(1 for m in EV if 110 + 2 * i <= m < 112 + 2 * i)) for i in range(20)]
assert len(EV) == 28 and [n for _, n in BINS] == [0, 1, 0, 0, 2, 3, 1, 5, 2, 2, 0, 0, 0, 1, 1, 2, 0, 5, 2, 1]
assert sum(n for x, n in BINS if 120 <= x < 130) == 13

ALT = ("A histogram of events in bins of 2 GeV against the mass of four leptons, from 110 to 150 GeV, with a row "
       "of short vertical lines under the bars, one line for each of the 28 events. The bars from 120 to 130 GeV "
       "are drawn in a different colour; the tallest, from 124 to 126 GeV, holds 5 events, and its lines crowd "
       "together. Beyond 130 GeV the bars are low until a second bar of 5 events from 144 to 146 GeV.")


@figure("f6-02-opening", size=(FULL, 2.4), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, (110, 150), (-1.6, 6), box=(0, 0, 5.0, 1.9))
    f.axes("m_{4\\ell}", "\\text{events per 2 GeV}", "GeV", "", xticks=[110, 120, 130, 140, 150],
           yticks=[0, 1, 2, 3, 4, 5], grid=False, over=0.1)
    c.segment(f(110, 0), f(150, 0), color="light", width=style.GRID)
    for x, n in BINS:
        hbar(c, f, x, x + 2, n, color="accent" if 120 <= x < 130 else "ink", k=0.55 if 120 <= x < 130 else 0.82)
    for m in EV:
        c.segment(f(m, -1.3), f(m, -0.4), color="accent" if 120 <= m < 130 else "ink", width=style.CTRL)
