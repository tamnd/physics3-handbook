"""A1, Chapter 11, fig:hub-slipher. The radial velocities of Slipher's 25 spiral nebulae (Table I of slipher1917), in
the data set hubble1929, as a bar chart: one box per nebula with its NGC number, stacked in bins of 200 km/s. Four
nebulae come closer (NGC 221, 224, 598 and 3031) and 21 move away. The dashed line is the mean with the signs,
502 km/s; Slipher's "arithmetic mean", 570 km/s, is the mean of the sizes, 573 km/s.

The program checks the numbers of sec:hub-hubble-law: 25 nebulae, 4 that come closer, the largest velocities +1100
and -300 km/s, and the two means.
"""

import math

import numpy as np

from phb.figlib import BACK, figure, style
from phb.figlib import physics as ph

from _a1_11 import slipher

NEB = sorted(slipher(), key=lambda r: r["v_kms"])
V = np.array([r["v_kms"] for r in NEB])
MEAN, MEAN_ABS = float(V.mean()), float(abs(V).mean())
assert len(V) == 25 and int((V < 0).sum()) == 4 and V.max() == 1100 and V.min() == -300
assert round(MEAN) == 502 and round(MEAN_ABS) == 573
BIN = 200.0
STACK: dict[int, list[dict]] = {}
for r in NEB:
    STACK.setdefault(math.floor(r["v_kms"] / BIN), []).append(r)
assert max(len(s) for s in STACK.values()) == 6

ALT = ("A bar chart of the radial velocities of 25 spiral nebulae measured by Slipher, in bins of 200 kilometres per "
       "second from minus 400 to plus 1200. Each nebula is a small box with its NGC number, and the boxes are "
       "stacked. Left of zero stand four outlined boxes, the nebulae that come closer: NGC 221, 224 and 598 near "
       "minus 300, and NGC 3031 just below zero. Right of zero stand 21 shaded boxes, the nebulae that move away. "
       "The highest stack, six boxes, is between 400 and 600. Four boxes stand at the far right, near plus 1100, "
       "among them NGC 1068 and NGC 4594. A dashed vertical line marks the mean, about plus 500.")


@figure("a1-11-slipher", size=(4.25, 2.2), aspect="auto", alt=ALT)
def bars(c):
    f = ph.Frame(c, (-400.0, 1200.0), (0.0, 7.0), box=(0.0, 0.0, 3.6, 1.75))
    f.axes("v", "N", "km/s", "", xticks=[-400, -200, 0, 200, 400, 600, 800, 1000, 1200], yticks=[0, 2, 4, 6],
           grid=False, over=(0.12, 0.1))
    for b, stack in STACK.items():
        for k, r in enumerate(stack):
            x0, x1, y0, y1 = b * BIN + 6, (b + 1) * BIN - 6, k + 0.05, k + 0.95
            box = [f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)]
            if r["v_kms"] < 0:
                c.polygon(box, color="series2", width=style.CURVE, fill="white")
            else:
                c.polygon(box, color="ink", width=style.CTRL, fill="light")
            c.text(f((b + 0.5) * BIN, k + 0.5), f"{r['ngc']:.0f}", size="footnotesize")
    c.path([f(MEAN, 0), f(MEAN, 6.6)], color="ink", width=style.CURVE, dash="dashed", layer=BACK)
    c.text(f(MEAN, 6.6), "mean", pos="above", gap=1, size="footnotesize")
