"""F2, Chapter 12, fig:sys-exr-drift. Forty simulated readings of a 200 g mass on a scale that warms up (exr:sys-drift).

The readings EXD_X of _f2_12.py, one a minute for 40 minutes, made from a drift of EXD_RATE g per minute and a normal
scatter of EXD_SIGMA g and rounded to the 0.01 g of the display. (a) The readings against the time. (b) The same
readings as a histogram of counts in cells of 0.01 g, the order of the readings lost. The asserts check the numbers
of the caption.
"""

from collections import Counter

from _f2_12 import EXD_N, EXD_T, EXD_X

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

VALS = [round(float(v), 2) for v in EXD_X]
COUNT = Counter(VALS)
CELLS = [round(199.99 + 0.01 * k, 2) for k in range(9)]
assert EXD_N == 40 and min(VALS) == 199.99 and max(VALS) == 200.07 and sum(COUNT.values()) == 40
TOP = max(COUNT.values())
assert TOP <= 10

ALT = ("Two panels. (a) Forty dots of the reading in g, from 199.98 to 200.08, against the time in minutes from 0 to 40:"
       " the dots climb from about 200.00 at the start to about 200.06 at the end, with some scatter about a rising line."
       " (b) A histogram of the same readings in g from 199.99 to 200.07 in cells of 0.01 g, counts from 0 to 10: the "
       "bars spread over the whole range with no single peak.")


def fmt(v):
    return f"{v:.2f}"


@figure("f2-12-exr-drift", size=(FULL, 2.4), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def drift(a, b):
    f = ph.Frame(a, (0, 40), (199.98, 200.08), box=(0, 0, 2.3, 1.7))
    f.axes("t", "m", "min", "g", xticks=(0, 10, 20, 30, 40), yticks=(199.98, 200.00, 200.02, 200.04, 200.06,
           200.08), yticklabels=[fmt(v) for v in (199.98, 200.00, 200.02, 200.04, 200.06, 200.08)], grid=False,
           over=0.1)
    for t, x in zip(EXD_T, VALS):
        f.point(float(t), x, color="accent", r=1.3)
    g = ph.Frame(b, (199.985, 200.075), (0, 10), box=(0, 0, 1.7, 1.7))
    g.axes("m", r"\text{count}", "g", "", xticks=(199.99, 200.03, 200.07), xticklabels=("199.99", "200.03", "200.07"),
           yticks=(0, 5, 10), grid=False, over=0.1)
    for v in CELLS:
        n = COUNT.get(v, 0)
        if n:
            b.region([g(v - 0.004, 0), g(v + 0.004, 0), g(v + 0.004, n), g(v - 0.004, n)], color="accent", k=0.6,
                     edge="accent")
