"""F2, Chapter 11, fig:mcp-tower-angles. The tower at three angles of sight (sec:mcp-nonlinear).

The histograms of the 10^6 simulated heights tower_y(theta) for theta = 30, 60 and 80 degrees, drawn as densities,
each with the normal density of the law of propagation (tower_law) as a curve. The asserts check what the caption
says of each panel: at 30 degrees the histogram and the curve agree within 3 percent of the peak in every cell; at 60
degrees more of the histogram than of the curve lies above h + 2u and less below h - 2u; at 80 degrees the histogram
peaks left of the law's estimate and has a long right tail.
"""

import math

import numpy as np

from _f2_11 import gauss_pdf, hist, law_curve, steps, tower_law, tower_y

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

PANELS = (  # theta, lo, hi, cell, top, x ticks, y ticks
    (30, 4.8, 6.8, 0.04, 2.0, (5, 6), (0, 1, 2)),
    (60, 15.0, 20.0, 0.1, 0.7, (15, 17.5, 20), (0, 0.3, 0.6)),
    (80, 30.0, 100.0, 1.0, 0.08, (30, 60, 90), (0, 0.04, 0.08)),
)
DENS, LAW = {}, {}
for th, lo, hi, w, top, _, _ in PANELS:
    y = tower_y(th)
    L = tower_law(th)
    d = hist(y, lo, hi, round((hi - lo) / w))
    assert len(y) == 10 ** 6 and max(d) < 0.92 * top and gauss_pdf(L["h"], L["h"], L["u"]) < 0.92 * top
    assert ((y < lo) | (y >= hi)).sum() < 500
    DENS[th], LAW[th] = d, L
L30 = LAW[30]
assert max(abs(v - gauss_pdf(4.8 + (k + 0.5) * 0.04, L30["h"], L30["u"])) for k, v in enumerate(DENS[30])) < (
    0.03 * gauss_pdf(L30["h"], L30["h"], L30["u"]))
y60, L60 = tower_y(60), LAW[60]
p_hi, p_lo = float(np.mean(y60 > L60["h"] + 2 * L60["u"])), float(np.mean(y60 < L60["h"] - 2 * L60["u"]))
tail = 0.5 * math.erfc(2 / math.sqrt(2))
assert p_hi > 1.1 * tail and p_lo < 0.95 * tail
d80, L80 = DENS[80], LAW[80]
assert 30 + d80.index(max(d80)) < L80["h"] and d80[60] > 0          # the peak left of 56.7 m, a tail past 90 m

ALT = ("Three panels, each a histogram of the height h in m drawn as a density, with a smooth bell curve over it. (a) "
       "theta = 30 degrees, h from 4.8 to 6.8: the bars and the curve coincide, a bell peaking at about 1.7 near 5.77 "
       "m. (b) theta = 60 degrees, h from 15 to 20: a bell peaking at about 0.57 near 17.3 m, its right flank a little"
       " above the curve and its left flank a little below. (c) theta = 80 degrees, h from 30 to 100: the bars peak at"
       " about 0.07 near 55 m, left of the curve's peak, and fall in a long tail to the right.")


@figure("f2-11-tower-angles", size=(FULL, 2.2), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def tower_angles(a, b, c):
    for cv, (th, lo, hi, w, top, xt, yt) in zip((a, b, c), PANELS):
        f = ph.Frame(cv, (lo, hi), (0, top), box=(0, 0, 1.45, 1.5))
        f.axes("h", "p(h)", "m", "m^{-1}", xticks=xt, yticks=yt, grid=False, over=0.1)
        steps(cv, f, DENS[th], lo, w)
        law_curve(f, LAW[th]["h"], LAW[th]["u"], lo, hi)
        cv.label(f(hi, top), rf"\theta = {th}^\circ", pos="below left", gap=1)
