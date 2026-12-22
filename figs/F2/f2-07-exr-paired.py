"""F2, Chapter 7, fig:cov-exr-paired (exr:cov-paired). The five pairs of readings of two channels of one data logger:
the reading w against the reading q, in volts, one dot for each moment. No line is drawn and no result is printed; the
readings come from _f2_07 (EQ, EW), and the asserts keep every dot inside the frame.
"""

from _f2_07 import EQ, EW

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

XR, YR = (0.97, 1.07), (1.95, 2.08)
assert len(EQ) == len(EW) == 5
assert all(XR[0] < q < XR[1] and YR[0] < w < YR[1] for q, w in zip(EQ, EW))

ALT = ("A scatter plot of the reading w in volts, from 1.95 to 2.08, against the reading q in volts, from 0.97 to "
       "1.07. Five dots, one for each moment, at q = 0.99, 1.00, 1.02, 1.04 and 1.05 with w = 1.97, 1.99, 2.01, "
       "2.05 and 2.06. The dots lie close to a rising line; no line is drawn.")


@figure("f2-07-exr-paired", size=(WIDE, 2.4), alt=ALT)
def exr_paired(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 2.9, 1.9))
    f.axes("q", "w", "V", "V", xticks=(0.98, 1.00, 1.02, 1.04, 1.06), yticks=(1.96, 2.00, 2.04),
           xticklabels=("0.98", "1.00", "1.02", "1.04", "1.06"), yticklabels=("1.96", "2.00", "2.04"), over=0.15)
    for q, w in zip(EQ, EW):
        f.point(q, w, color="accent", r=2.6)
