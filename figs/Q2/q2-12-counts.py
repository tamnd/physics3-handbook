"""Q2, Chapter 12, fig:vwk-counts. Neutrons behind a slit against its height, with the two ideas of the lab.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import BG, COUNTS, Z0, ZEROS, near  # noqa: E402

X = 13.0
C = sum((n - BG) / h ** 1.5 for h, n, _ in COUNTS[-5:]) / 5
D = sum((n - BG) / (h - X) ** 1.5 for h, n, _ in COUNTS[-5:]) / 5
assert near(C, 0.361, 0.001) and all(near(0.36 * h ** 1.5, v, 0.05) for h, v in ((12.4, 15.7), (15.5, 22.0), (18.5, 28.6)))
ALT = ("The rate in counts per 1000 seconds, without the background, against the height of the slit from 8 to 31 micrometres. The dots with error bars lie on "
       "zero up to 14, then rise faster and faster to 62 at 30. A red curve starts at 13 and follows them. A grey curve starts at 8 with a rate of 8 and lies far above the "
       "dots until 27. Dotted upright lines are at 13.7 and 24.0.")


@figure("q2-12-counts", size=(FULL, 3.0), alt=ALT)
def counts(c):
    f = ph.Frame(c, (8, 31), (0, 70), box=(0, 0, 9.2, 4.8))
    f.axes(r"h\;(\mu\mathrm{m})", "N", "", "", xticks=range(10, 31, 5), yticks=range(0, 71, 10), over=(0.25, 0.2))
    for n in (1, 2):
        x = ZEROS[n - 1] * Z0
        c.segment(f(x, 0), f(x, 70), color="ink", width=style.CTRL, dash="dotted")
        c.label(f(x, 66), f"h_{n}", pos="left", gap=3)
    hs = [8 + 0.1 * i for i in range(231)]
    c.path([f(h, C * h ** 1.5) for h in hs], color="muted", width=style.CURVE)
    c.curve([f(h, D * (h - X) ** 1.5) for h in hs if h >= X and D * (h - X) ** 1.5 < 69])
    f.errorbars([h for h, _, _ in COUNTS], [n - BG for _, n, _ in COUNTS], yerr=[e for _, _, e in COUNTS])
    c.text(f(17.2, C * 17.2 ** 1.5), "balls", pos="above left", color="muted", gap=4)
