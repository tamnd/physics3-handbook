"""M2, Chapter 8, fig:stw-gibbs-zoom. The partial sums S_N of the constant h on 0 <= x <= 0.15 L near the jump at
x = 0, N = 9, 27, 81. The first peak is at x = L/(N + 1), height 1.182h, 1.179h, 1.179h; dotted line at the limit
1.179h (h = 1)."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _m2_08 import series, square_b

ALT = ("A graph of the part of the string next to the jump at x = 0, up to 0.15 L. Three curves, for 9, 27 and 81 "
       "terms, rise from zero, overshoot h and wiggle about it. Their first peaks reach the same height, a dotted "
       "line at 1.179 h, but the peak for 81 terms is nine times closer to the jump than the peak for 9 terms.")


@figure("m2-08-gibbs-zoom", size=(WIDE, 2.5), alt=ALT)
def gibbs_zoom(c):
    xs = np.linspace(0, 0.15, 1501)
    fr = ph.Frame(c, (0, 0.15), (0, 1.3), box=(0, 0, 5, 3))
    fr.axes("x/L", "S_N/h", xticks=[0, 0.05, 0.1, 0.15], xticklabels=["0", "0.05", "0.1", "0.15"],
            yticks=[0, 0.5, 1, 1.179], yticklabels=["0", "0.5", "1", "1.179"])
    c.path([fr(0, 1.179), fr(0.15, 1.179)], color="mutedtext", width=style.CONSTR, dash="dotted")
    for n, col, w in ((9, "muted", style.VECTOR), (27, "ink", style.VECTOR), (81, "accent", style.CURVE)):
        s = series(xs, square_b(np.arange(1, n + 1)))
        fr.curve((xs, s), color=col, width=w)
        xp = 1 / (n + 1)
        yp = float(series([xp], square_b(np.arange(1, n + 1)))[0])
        assert abs(yp - {9: 1.182, 27: 1.179, 81: 1.179}[n]) < 6e-4
        c.label(fr(xp, yp), f"N = {n}", pos="above", size="small", color="mutedtext" if col == "muted" else col)
