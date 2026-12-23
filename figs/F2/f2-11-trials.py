"""F2, Chapter 11, fig:mcp-trials. The tower from the first M simulated trials (sec:mcp-method).

Three histograms of the first M heights of tower_y(80), for M = 100, 10^4 and 10^6, drawn as densities (cells 2.5 m
wide for M = 100, 1 m for the others) from 30 m to 100 m, each with the normal density of the law as a curve. The
asserts check the estimates, standard uncertainties and intervals of the caption.
"""

from _f2_11 import hist, law_curve, steps, summary, tower_law, tower_y

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

LO, HI, TOP = 30.0, 100.0, 0.1
Y = tower_y(80)
LAW = tower_law(80)
RUNS = ((100, 2.5), (10 ** 4, 1.0), (10 ** 6, 1.0))
NAME = {100: "M = 100", 10 ** 4: "M = 10^4", 10 ** 6: "M = 10^6"}
EXPECT = {100: ("57.40", "5.59", "47.74", "70.92"), 10 ** 4: ("57.24", "6.03", "47.24", "70.67"),
          10 ** 6: ("57.31", "6.03", "47.22", "70.74")}
DENS = {}
for m, w in RUNS:
    s = summary(Y[:m])
    assert (f"{s['mean']:.2f}", f"{s['sd']:.2f}", f"{s['sym'][0]:.2f}", f"{s['sym'][1]:.2f}") == EXPECT[m], m
    assert Y[:m].min() > LO and (Y[:m] >= HI).sum() < 10
    DENS[m] = hist(Y[:m], LO, HI, round((HI - LO) / w))
    assert max(DENS[m]) < 0.92 * TOP

ALT = ("Three panels, each a histogram of the height h in m, from 30 to 100, drawn as a density from 0 to 0.1 per "
       "metre, with the same smooth bell curve over it, peaking at 56.7 m. (a) M = 100: a few wide, ragged bars "
       "between about 47 m and 81 m, the tallest about 0.09. (b) M = 10^4: narrower bars that rise steeply on the "
       "left, peak near 55 m and fall in a long tail to the right, with some jitter. (c) M = 10^6: the same shape, "
       "smooth.")


@figure("f2-11-trials", size=(FULL, 2.2), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def trials(a, b, c):
    for cv, (m, w) in zip((a, b, c), RUNS):
        f = ph.Frame(cv, (LO, HI), (0, TOP), box=(0, 0, 1.45, 1.5))
        f.axes("h", "p(h)", "m", "m^{-1}", xticks=(30, 60, 90), yticks=(0, 0.05, 0.1), grid=False, over=0.1)
        steps(cv, f, DENS[m], LO, w)
        law_curve(f, LAW["h"], LAW["u"], LO, HI)
        cv.label(f(86, 0.25 * TOP), NAME[m], pos="above", gap=1)
