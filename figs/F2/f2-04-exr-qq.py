"""F2, Chapter 4, fig:dis-exr-qq (exr:dis-shapes). Normal probability plots of two sets of 40 simulated readings
(seed 20261229). (a) Reaction times: a floor of 0.15 s plus an exponential wait of mean 0.08 s, skewed to the right.
(b) Lengths read by two students: 20 readings with Gaussian scatter 0.08 mm about 152.4 mm and 20 about 153.0 mm.
The k-th smallest reading is plotted against the Gaussian quantile of (k - 1/2)/40, with the least-squares line
through the middle half of the points. The asserts check the shapes that the caption and the solution describe.
"""

import numpy as np

from _f2_04 import zq

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 40
_RNG = np.random.default_rng(20261229)
TIMES = np.sort(0.15 + _RNG.exponential(0.08, N))
LENGTHS = np.sort(np.concatenate([_RNG.normal(152.4, 0.08, 20), _RNG.normal(153.0, 0.08, 20)]))
Z = np.array([zq((k + 0.5) / N) for k in range(N)])
MID = slice(10, 30)


def line(x):
    """Slope and intercept of the least-squares line through the middle half of the sorted readings x."""
    return np.polyfit(Z[MID], x[MID], 1)


_s, _i = line(TIMES)
assert TIMES[-1] < 0.65 and TIMES[-1] > _s * Z[-1] + _i + 0.05 and TIMES[0] > _s * Z[0] + _i
assert float(np.mean((TIMES - TIMES.mean()) ** 3)) / float(TIMES.std()) ** 3 > 1
assert LENGTHS[19] < 152.7 < LENGTHS[20] and LENGTHS[20] - LENGTHS[19] > 0.3

ALT = ("Simulated data, in two panels, each with 40 points of a reading against a quantile z from -2.5 to 2.5 and a "
       "straight line. (a) Reaction times from about 0.15 s to 0.6 s: on the left the points lie flat, above the "
       "line, and on the right they curve up far above it. (b) Lengths from about 152.2 mm to 153.2 mm: two flat "
       "runs of points, one near 152.4 mm and one near 153.0 mm, joined by a step at z = 0.")


@figure("f2-04-exr-qq", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def exr_qq(a, b):
    for cv, data, unit, yr, yt, name in (
            (a, TIMES, "s", (0.1, 0.65), (0.2, 0.3, 0.4, 0.5, 0.6), "reaction times"),
            (b, LENGTHS, "mm", (152.1, 153.3), (152.2, 152.6, 153.0), "two students")):
        f = ph.Frame(cv, (-2.6, 2.6), yr, box=(0, 0, 2.3, 1.8))
        f.axes("z", "x", "", unit, xticks=(-2, -1, 0, 1, 2), yticks=yt, grid=False, over=0.1,
               yticklabels=[f"{v:g}" if unit == "s" else f"{v:.1f}" for v in yt])
        s, i = line(data)
        z0, z1 = max(-2.5, (yr[0] - i) / s), min(2.5, (yr[1] - i) / s)
        f.curve(lambda z, s=s, i=i: s * z + i, z0, z1, color="muted", width=style.CTRL)
        for z, x in zip(Z, data):
            cv.point(f(z, x), r=1.3, color="accent")
        cv.caption = name
