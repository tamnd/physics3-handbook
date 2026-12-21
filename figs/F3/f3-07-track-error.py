"""F3, Chapter 7, fig:lsi-track-error. The error of a GPS track, and the length it gives.

(a) A piece of the simulated walk of _f3_07, 30 fixes (300 s) from fix 120: the true route (grey, with its points) and
the GPS fixes (accent, joined). The simulated errors have the size 3 m and change over about 60 s. (b) The length so
far against the time, from the true points and from the GPS fixes: 2.98 km and 3.14 km at the end, 5.2 percent more
(asserted). Each wobble of the track adds length, and none takes any away.
"""

import numpy as np
from _f3_07 import FIX, GPS_XY, TRUE_XY

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def run(p):
    return np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]


LT, LG = run(TRUE_XY) / 1000, run(GPS_XY) / 1000
T = np.arange(len(LT)) * FIX / 60
assert round(LT[-1], 2) == 2.98 and round(LG[-1], 2) == 3.14 and round(100 * (LG[-1] / LT[-1] - 1), 1) == 5.2
K0, K1 = 120, 150
PT, PG = TRUE_XY[K0:K1 + 1], GPS_XY[K0:K1 + 1]
C = PT.mean(axis=0)

ALT = ("(a) A close view of a short piece of the route, a smooth grey line with dots every 10 seconds, and the GPS "
       "fixes of the same times, joined in the accent colour. The fixes wander a few metres to each side of the "
       "route, and the line through them zig-zags. (b) A graph of the length walked so far against the time in "
       "minutes. Two lines start together and grow almost straight; the line of the GPS fixes ends higher, at 3.14 "
       "kilometres, than the line of the true route, at 2.98 kilometres.")


@figure("f3-07-track-error", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def track_error(a, b):
    pt, pg = PT - C, PG - C
    a.path(pt, color="muted", width=style.CURVE)
    for p in pt:
        a.point(p, color="muted", r=1.0)
    a.path(pg, color="accent", width=style.VECTOR)
    for p in pg:
        a.point(p, color="accent", r=1.0)
    lo = np.minimum(pt.min(axis=0), pg.min(axis=0))
    ph.dimension(a, (lo[0], lo[1] - 6), (lo[0] + 20, lo[1] - 6), r"20\,\mathrm{m}")
    a.caption = "300 s of the track"

    f = ph.Frame(b, (0, 100), (0, 3.4), box=(0, 0, 2.8, 2.0))
    f.axes("t", "L", "min", "km", xticks=[0, 25, 50, 75, 100], yticks=[0, 1, 2, 3])
    f.curve((T, LT), color="muted", width=style.CURVE)
    f.curve((T, LG), color="accent", width=style.VECTOR)
    b.label(f(T[-1], LG[-1]), r"3.14", pos="above", size="footnotesize", color="accent")
    b.label(f(T[-1], LT[-1]), r"2.98", pos="below right", size="footnotesize")
    b.caption = "the length so far"
