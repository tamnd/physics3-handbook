"""F3, Chapter 12, fig:fod-exr-probe. The reading of a probe moved from air at 20 C into boiling water
(exr:fod-probe).

The curve T = 100 - 80 exp(-t/7.5 s) C from 0 to 40 s (accent), the law of eq:fod-cooling-solution with the time
constant 7.5 s, as a recorder would draw it, on a grid of 5 s and 10 C so that it can be read. At 7.5 s it is at
70.6 C (asserted), and its tangent at t = 0 has the slope 10.67 C/s (asserted).
"""

import math

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

TP = 7.5
probe = lambda t: 100 - 80 * math.exp(-t / TP)
assert round(probe(TP), 1) == 70.6 and round(80 / TP, 2) == 10.67

ALT = ("A graph on a fine grid of a temperature against the time from 0 to 40 seconds. The curve starts at 20 degrees,"
       " rises steeply and then more and more slowly toward 100 degrees, which it nearly reaches after 30 seconds.")


@figure("f3-12-exr-probe", size=(HALF, 1.95), alt=ALT)
def exr_probe(c):
    f = ph.Frame(c, (0, 40), (0, 100), box=(0, 0, 1.9, 1.45))
    f.axes("t", "T", "s", "^\\circ C", xticks=[0, 5, 10, 15, 20, 25, 30, 35, 40],
           xticklabels=["0", "", "10", "", "20", "", "30", "", "40"],
           yticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
           yticklabels=["0", "", "20", "", "40", "", "60", "", "80", "", "100"], grid=True, over=0.15)
    f.curve(probe, 0, 40, color="accent")
