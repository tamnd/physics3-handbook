"""F6, Chapter 1, fig:prb-opening. The spectrum of the mass of four leptons in the CMS open data of 2011 and 2012.

The 102 events with 70 <= m4l < 181 GeV of data/F6/cms-higgs4l, in 37 bins of 3 GeV. The peak near 91 GeV is the Z
boson decaying to four leptons; the bin from 124 to 127 GeV holds 7 events, drawn in the accent.
"""

from _f6_01 import HI, LO, W, bins, hbar

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

BINS = bins()
assert len(BINS) == 37 and sum(n for _, n in BINS) == 102
assert max(n for _, n in BINS) == 16 and dict(BINS)[124.0] == 7
assert [n for x, n in BINS if 112 <= x < 124 or 127 <= x < 139] == [1, 0, 3, 3, 2, 0, 0, 2]

ALT = ("A histogram of the number of events in bins of 3 GeV against the mass of four leptons, from 70 to 181 GeV. A "
       "tall peak near 90 GeV reaches 16 events, labelled Z. Beyond 100 GeV most bins hold 0 to 4 events. One bar, "
       "from 124 to 127 GeV, is drawn in a different colour and holds 7 events, labelled 7 events. Its neighbours "
       "hold 3 and 2.")


@figure("f6-01-opening", size=(FULL, 2.5), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, (LO, HI), (0, 18), box=(0, 0, 5.0, 2.0))
    f.axes("m_{4\\ell}", "\\text{events per 3 GeV}", "GeV", "", xticks=[70, 90, 110, 130, 150, 170],
           yticks=[0, 5, 10, 15], grid=False, over=0.1)
    for x, n in BINS:
        if x == 124.0:
            hbar(c, f, x, x + W, n, color="accent", k=0.55)
        else:
            hbar(c, f, x, x + W, n, color="ink", k=0.82)
    c.text(f(89.5, 16), "Z", pos="above")
    c.text(f(125.5, 7), "7 events", pos="above")
