"""F4, Chapter 10, fig:bsl-basketball. The ten lowest modes of the air in a basketball against the measured peaks.

Predicted: f = z c/(2 pi a) with a = 0.116 m and c = 343 m/s, z the zeros of j_l' (dzero() of _f4_10b), asserted to
the nearest hertz: 980, 1573, 2115, 2124, 2657, 2796, 3431, 3636, 4040, 4332. Measured: the peaks of Russell (2010),
Table I, with the middle of a split group: 963, 1565, 2111, 2129, 2664, 2784.5, 3419, 3619, 4019, 4316. The top row
holds the predictions (open circles), the bottom row the measurements (accent dots), joined by thin lines. The labels
(l, k) alternate above the top row and below the bottom row, so that the close pair (0, 1) and (3, 1) gets one each.
"""

import math

from _f4_10b import dzero, xaxis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, C = 0.116, 343.0
MODES = [(1, 1), (2, 1), (0, 1), (3, 1), (4, 1), (1, 2), (2, 2), (0, 2), (3, 2), (1, 3)]
PRED = [dzero(l, k) * C / (2 * math.pi * A) for l, k in MODES]
MEAS = [963, 1565, 2111, 2129, 2664, 2784.5, 3419, 3619, 4019, 4316]
assert [round(f) for f in PRED] == [980, 1573, 2115, 2124, 2657, 2796, 3431, 3636, 4040, 4332]
assert all(abs(p / m - 1) < 0.02 for p, m in zip(PRED, MEAS, strict=True))
TOP, LOW = 0.75, 0.3

ALT = ("Two rows of ten marks along a frequency axis from 0.8 to 4.5 kilohertz. The top row, open circles, holds "
       "the frequencies predicted for a ball of air 11.6 centimetres in radius; the bottom row, filled dots, the "
       "peaks measured in a basketball. Thin lines join each pair, and they are almost vertical, since every "
       "measured peak lies within 2 percent of its prediction. Each pair is labelled with its two numbers (l, k).")


@figure("f4-10-basketball", size=(FULL, 1.5), alt=ALT)
def basketball(c):
    f = ph.Frame(c, (0.8, 4.5), (0, 1.1), box=(0, 0, 4.4, 1.2))
    xaxis(c, f, 0.8, 4.5, [1, 2, 3, 4], "f", "kHz")
    c.text(f(0.8, TOP), "predicted", pos="left", size="small")
    c.text(f(0.8, LOW), "measured", pos="left", size="small")
    for i, ((l, k), p, m) in enumerate(zip(MODES, PRED, MEAS, strict=True)):
        c.path([f(p / 1000, TOP), f(m / 1000, LOW)], color="muted", width=style.CONSTR)
        f.point(p / 1000, TOP, color="ink", hollow=True, r=1.8)
        f.point(m / 1000, LOW, color="accent", r=1.8)
        if i % 2 == 0:
            c.label(f(p / 1000, TOP), f"({l},{k})", pos="above", size="small", gap=3)
        else:
            c.label(f(m / 1000, LOW), f"({l},{k})", pos="below", size="small", gap=3)
