"""Q2, Chapter 11, fig:ptb-orders. The equation for the levels, sorted by powers of the small number eta.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

ROWS = [(r"\eta^0", [r"\hat{H}_0\lvert n\rangle", "", "", r"E_n^{(0)}\lvert n\rangle", "", ""]),
        (r"\eta^1", [r"\hat{H}_0\lvert n^{(1)}\rangle", r"\hat{H}'\lvert n\rangle", "", r"E_n^{(0)}\lvert n^{(1)}\rangle", r"E_n^{(1)}\lvert n\rangle", ""]),
        (r"\eta^2", [r"\hat{H}_0\lvert n^{(2)}\rangle", r"\hat{H}'\lvert n^{(1)}\rangle", "", r"E_n^{(0)}\lvert n^{(2)}\rangle",
                   r"E_n^{(1)}\lvert n^{(1)}\rangle", r"E_n^{(2)}\lvert n\rangle"])]
NEW = {(1, 0), (1, 3), (1, 4), (2, 0), (2, 3), (2, 5)}  # the terms with an unknown of this layer
XS = (1.5, 3.4, 4.45, 5.5, 7.4, 9.3)
assert near(len(NEW), 6, 0)
ALT = ("Three horizontal layers, marked eta to the power 0, 1 and 2. The first one says H zero on n equals E zero times n. The second one has two terms on the left "
       "side and two on the right. The third one has two terms on the left side and three on the right. In each layer the terms with "
       "its new state and its new energy are red. Arrows lead from each layer down to the next one.")


@figure("q2-11-orders", size=(FULL, 2.3), alt=ALT)
def orders(c):
    for i, (name, terms) in enumerate(ROWS):
        y = -1.5 * i
        c.region([(0.45, y - 0.5), (10.3, y - 0.5), (10.3, y + 0.5), (0.45, y + 0.5)], color="ink", k=0.95 - 0.04 * i)
        c.label((0.3, y), name, pos="left")
        last = 0
        for j, t in enumerate(terms):
            if not t:
                continue
            c.label((XS[j], y), t, pos="center", color="accent" if (i, j) in NEW else "ink")
            if j not in (0, 3):
                c.label(((XS[j] + XS[j - 1]) / 2, y), "+", pos="center")
            last = j
        c.label((XS[2], y), "=", pos="center")
        assert last >= 3
        if i:
            c.arrow((0.9, y + 0.97), (0.9, y + 0.55), color="muted", width=style.VECTOR)
