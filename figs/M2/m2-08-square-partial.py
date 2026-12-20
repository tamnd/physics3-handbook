"""M2, Chapter 8, fig:stw-square-partial. The partial sums S_N of the series of the constant h on [0, L],
b_n = 4h/(n pi) for odd n, for N = 1, 3, 9, 27 (accent), on the square wave (grey dashed) that the series repeats on
-L <= x <= 2L. h = 1."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import series, square_b

ALT = ("Four small graphs. In each, a dashed square wave jumps between plus and minus h at x = 0 and x = L, and a "
       "solid curve is the sum of the first terms of the series. With one term it is a single sine wave. With more "
       "terms it hugs the flat parts, but next to every jump it overshoots and wiggles; the first peak stays about "
       "as high for 27 terms as for 9, and only moves closer to the jump.")


@figure("m2-08-square-partial", size=(FULL, 2.9), panels=4, cols=2, alt=ALT)
def square_partial(*cs):
    xs = np.linspace(-1, 2, 1801)
    sq = np.where(np.mod(xs, 2) < 1, 1.0, -1.0)
    for c, n in zip(cs, (1, 3, 9, 27)):
        fr = ph.Frame(c, (-1.15, 2), (-1.35, 1.35), box=(0, 0, 4, 1.6))
        fr.axes("x", "y", xticks=[-1, 0, 1, 2], xticklabels=["-L", "0", "L", "2L"], yticks=[-1, 0, 1],
                yticklabels=["-h", "0", "h"], xat=0, yat=-1.15)
        segs = np.split(np.arange(len(xs)), np.where(np.diff(sq) != 0)[0] + 1)
        for idx in segs:
            fr.curve((xs[idx], sq[idx]), color="muted", width=style.VECTOR, dash="dashed")
        s = series(xs, square_b(np.arange(1, n + 1)))
        fr.curve((xs, s), color="accent", width=style.CURVE)
        if n >= 9:
            peak = s[(xs > 0) & (xs < 0.5)].max()
            assert 1.17 < peak < 1.19
        c.caption = f"$N = {n}$"
