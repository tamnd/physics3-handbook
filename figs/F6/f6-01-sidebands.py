"""F6, Chapter 1, fig:prb-sidebands. The window and the two sidebands on the spectrum of four leptons.

The events of data/F6/cms-higgs4l from 97 to 154 GeV in bins of 3 GeV. The window 121 to 130 GeV holds 12 events; the
sidebands 103 to 118 and 133 to 148 GeV hold 3 and 11, 14 in 30 GeV. A flat background with that density is 1.4
events per bin of 3 GeV, and 4.2 in the window.
"""

from _f6_01 import B, N_SIDE, SIDES, W, W_SIDE, WIN, bins, hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BINS = bins(97, 154, W)
LEVEL = N_SIDE / W_SIDE * W
assert abs(LEVEL - 1.4) < 1e-12 and abs(B - 4.2) < 1e-12
assert sum(n for x, n in BINS if WIN[0] <= x < WIN[1]) == 12

ALT = ("A histogram of events in bins of 3 GeV against the mass of four leptons, from 97 to 154 GeV. Two shaded "
       "bands, from 103 to 118 GeV and from 133 to 148 GeV, are labelled sideband, and a band of another shade "
       "from 121 to 130 GeV is labelled window. The bars in the window hold 3, 7 and 2 events. A dashed horizontal "
       "line at 1.4 events per bin, the flat background, runs across the plot and is labelled 1.4 in the empty gap "
       "just right of the window.")


@figure("f6-01-sidebands", size=(FULL, 2.4), aspect="auto", alt=ALT)
def sidebands(c):
    f = ph.Frame(c, (97, 154), (0, 9), box=(0, 0, 5.0, 1.9))
    f.axes("m_{4\\ell}", "\\text{events per 3 GeV}", "GeV", "", xticks=[100, 110, 120, 130, 140, 150],
           yticks=[0, 2, 4, 6, 8], grid=False, over=0.1)
    for lo, hi in SIDES:
        c.region([f(lo, 0), f(hi, 0), f(hi, 9), f(lo, 9)], color="ink", k=0.92)
        c.text(f((lo + hi) / 2, 9), "sideband", pos="below")
    c.region([f(WIN[0], 0), f(WIN[1], 0), f(WIN[1], 9), f(WIN[0], 9)], color="accent", k=0.88)
    c.text(f(sum(WIN) / 2, 9), "window", pos="below")
    for x, n in BINS:
        hbar(c, f, x, x + W, n, color="accent" if WIN[0] <= x < WIN[1] else "ink", k=0.55)
    c.segment(f(97, LEVEL), f(154, LEVEL), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(130.4, LEVEL), "1.4", pos="above right")
