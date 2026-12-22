"""F3, Chapter 7, fig:lsi-misc-fixes. More fixes do not give a better length of a track.

The simulated walk up Nui Ba Den of _f3_07, with the true points every 1 s (5964 points, 2.98 km on the map) and 20
simulated GPS records with the error model of sec:lsi-paths-data (3 m, changing over 60 s), seeds 100 to 119. From each
record we keep one fix in k, for k = 1, 2, 5, 10, 20, 30, 60, 120 and 300 s, and add the straight steps. (a) The mean
length of the 20 records against the time between two fixes, with the scatter of the 20 as error bars (smaller than the dots), and the length
of the true points with the same spacing. Asserted: 4.88 km at 1 s, 3.15 km at 10 s, 3.00 km at 60 s and 2.95 km at
300 s from the fixes; the true points give 2.98 km up to 60 s and 2.95 km at 300 s, where the steps cut the bends.
(b) A piece of 120 s of the first record: the true route (grey), the fixes every 1 s (accent, joined) and every 30 s
(ink, joined).
"""

import math

import numpy as np
from _f3_07 import SIGMA_GPS, TAU_GPS, _smooth_route

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TRUE = _smooth_route(fix=1.0)
KS = [1, 2, 5, 10, 20, 30, 60, 120, 300]
RHO = math.exp(-1.0 / TAU_GPS)


def length(p) -> float:
    return float(np.hypot(*np.diff(p, axis=0).T).sum())


def every(k: int) -> np.ndarray:
    idx = np.arange(0, len(TRUE), k)
    return idx if idx[-1] == len(TRUE) - 1 else np.r_[idx, len(TRUE) - 1]


def record(seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    e = np.zeros_like(TRUE)
    e[0] = rng.normal(0, SIGMA_GPS, 2)
    for i in range(1, len(e)):
        e[i] = RHO * e[i - 1] + math.sqrt(1 - RHO**2) * rng.normal(0, SIGMA_GPS, 2)
    return TRUE + e


RECS = [record(100 + j) for j in range(20)]
LT = np.array([length(TRUE[every(k)]) for k in KS]) / 1000
LG = np.array([[length(r[every(k)]) for r in RECS] for k in KS]) / 1000
MG, SG = LG.mean(axis=1), LG.std(axis=1)
assert len(TRUE) == 5964 and round(LT[0], 2) == 2.98
got = dict(zip(KS, np.round(MG, 2), strict=True))
assert got[1] == 4.88 and got[10] == 3.15 and got[60] == 3.00 and got[300] == 2.95
assert round(LT[KS.index(60)], 2) == 2.98 and round(LT[-1], 2) == 2.95
X = np.log10(KS)

K0 = 2400
PIECE = slice(K0, K0 + 121)
P_TRUE, P_GPS = TRUE[PIECE], RECS[0][PIECE]
C = P_TRUE.mean(axis=0)

ALT = ("Simulated tracks, two parts. (a) A graph of the length of the track in kilometres, from 2.5 to 5, against "
       "the time between two fixes in seconds, from 1 to 300 on a scale of powers of ten. The length from the true "
       "points is a flat line near 2.98 kilometres that dips to 2.95 at 300 seconds. The length from the GPS fixes, "
       "in the accent colour, is 4.88 kilometres for a fix every second, falls to 3.15 at 10 seconds and 3.00 at 60 "
       "seconds, and meets the true line near 120 seconds. (b) A close view of two minutes of the walk: the true "
       "route as a smooth grey line, the fixes of every second joined in the accent colour as a line that wobbles "
       "a little about it, and the fixes of every 30 seconds joined in ink as five straight steps.")


@figure("f3-07-misc-fixes", size=(FULL, 2.5), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def fixes(a, b):
    f = ph.Frame(a, (0, 2.6), (2.5, 5.0), box=(0, 0, 3.3, 2.3))
    f.axes(r"\Delta t", "L", "s", "km", xticks=list(np.log10([1, 10, 100])) + [math.log10(300)],
           xticklabels=["1", "10", "100", "300"], yticks=[2.5, 3.0, 3.5, 4.0, 4.5, 5.0], over=0.25)
    f.curve((X, LT), color="ink", width=style.CURVE)
    f.curve((X, MG), color="accent", width=style.CURVE)
    f.errorbars(X, MG, yerr=SG, cap=0, r=1.8, color="accent")
    a.text(f(1.3, 2.75), "true points", pos="center", size="footnotesize", halo=True)
    a.text(f(0.75, 3.75), "GPS fixes", pos="right", size="footnotesize", color="accent", halo=True)
    a.text(f(1.7, 4.7), "simulated tracks", pos="center", size="footnotesize")
    a.caption = "the length of the track"

    k = 1 / 32.0
    b.path((P_TRUE - C) * k, color="muted", width=style.CURVE)
    b.path((P_GPS - C) * k, color="accent", width=style.CONSTR)
    sub = P_GPS[::30] - C
    b.path(sub * k, color="ink", width=style.VECTOR)
    for p in sub:
        b.point(p * k, color="ink")
    ph.dimension(b, (0.1, -0.95), (0.1 + 20 * k, -0.95), r"20\,\mathrm{m}", offset=0.0)
    b.caption = "two minutes of the walk"
