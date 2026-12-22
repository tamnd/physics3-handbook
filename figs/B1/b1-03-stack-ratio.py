"""B1, Chapter 3, fig:bnc-stack-ratio, Section 5 (stacked balls). The height of the top ball over the drop height,
H/h = ((e(2 + e) - r)/(1 + r))^2 (eq:bnc-stack-height, no air), against the mass ratio r = m/M from 0 to 1, for
e = 1, 0.9 and 0.8. At r = 0 the curves start at 9, 6.81 and 5.02; at r = 1 the elastic curve ends at 1."""

from phb.figlib import figure
from phb.figlib import physics as ph


def hh(r, e):
    return ((e * (2 + e) - r) / (1 + r)) ** 2


assert abs(hh(0, 1) - 9) < 1e-12 and abs(hh(0, 0.9) - 6.81) < 5e-3 and abs(hh(0, 0.8) - 5.02) < 5e-3
assert abs(hh(1, 1) - 1) < 1e-12
assert abs(hh(0.0045, 1) - 8.89) < 5e-3 and abs(hh(0.0045, 0.8) - 4.95) < 5e-3

ALT = ("A graph of H over h, from 0 to 9, against the mass ratio r, from 0 to 1. Three curves fall from left to "
       "right. The top one starts at 9 and ends at 1. The middle one starts near 6.8, and the lowest starts near "
       "5.0; both end below 1. A legend at the upper right names them, each in the colour of its curve, from top to "
       "bottom: e = 1, e = 0.9 and e = 0.8.")


@figure("b1-03-stack-ratio", size=(4.2, 2.4), aspect="auto", alt=ALT)
def stack_ratio(c):
    ph.plot_frame(c, 0, 1, 0, 9.5, x="r", y="H/h", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 1, 3, 5, 7, 9])
    rs = [k / 200 for k in range(201)]
    for e, col, y in ((1.0, "series1", 8.2), (0.9, "series2", 7.0), (0.8, "series3", 5.8)):
        pts = [(r, hh(r, e)) for r in rs]
        c.curve(pts, color=col)
        c.label((0.72, y), rf"e = {e:g}", pos="right", color=col)
