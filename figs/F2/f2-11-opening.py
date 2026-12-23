"""F2, Chapter 11, fig:mcp-opening. The simulated heights of a tower seen at a steep angle (opening).

The histogram of the 10^6 simulated heights h = d tan(theta) of tower_y(80), drawn as a density in cells 1 m wide
from 30 m to 100 m, with the normal density of the law of propagation (tower_law) over it as a curve. Two bars under
the plot mark the 95 percent coverage intervals of the law and of the simulation. The asserts check the numbers of
the caption and that the histogram fits inside the plot.
"""

from _f2_11 import K95, gauss_pdf, hist, ibar, law_curve, steps, summary, tower, tower_law, tower_y

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

LO, HI, W, TOP = 30.0, 100.0, 1.0, 0.08
Y = tower_y(80)
S = tower(80)
LAW = tower_law(80)
DENS = hist(Y, LO, HI, round((HI - LO) / W))
assert S["M"] == 10 ** 6 and abs(summary(Y)["mean"] - S["mean"]) < 1e-12
assert (f"{LAW['h']:.2f}", f"{LAW['u']:.2f}") == ("56.71", "5.79")
assert (f"{LAW['int'][0]:.2f}", f"{LAW['int'][1]:.2f}") == ("45.37", "68.06")
assert abs(LAW["int"][1] - LAW["h"] - K95 * LAW["u"]) < 1e-9
assert (f"{S['sym'][0]:.2f}", f"{S['sym'][1]:.2f}") == ("47.22", "70.74")
assert Y.min() > LO and (Y >= HI).sum() < 20 and max(DENS) < 0.9 * TOP
PEAK = DENS.index(max(DENS)) * W + LO
assert DENS[15] < gauss_pdf(45.5, LAW["h"], LAW["u"]) and DENS[45] > 3 * gauss_pdf(75.5, LAW["h"], LAW["u"])
assert PEAK < LAW["h"] and DENS[round((90 - LO) / W)] > 0      # it peaks left of the law and has a tail past 90 m

ALT = ("A histogram of the height h in m, from 30 to 100, drawn as a density from 0 to 0.08 per metre. The bars rise "
       "steeply from near 40 m to a peak of about 0.07 at 55 m, and fall slowly in a long tail to the right that "
       "reaches past 90 m. A smooth bell curve over them peaks at 56.7 m and is symmetric: it lies above the bars on "
       "the left flank and below them in the tail. Under the plot, two horizontal bars: law, from 45.37 to 68.06, and "
       "simulation, from 47.22 to 70.74.")


@figure("f2-11-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    f = ph.Frame(c, (LO, HI), (0, TOP), box=(0, 0, 4.3, 1.9))
    f.axes("h", "p(h)", "m", "m^{-1}", xticks=(30, 40, 50, 60, 70, 80, 90, 100), yticks=(0, 0.02, 0.04, 0.06, 0.08),
           grid=False, over=0.1)
    steps(c, f, DENS, LO, W)
    law_curve(f, LAW["h"], LAW["u"], LO, HI)
    ibar(c, f, *LAW["int"], 0, r"\text{law}")
    ibar(c, f, *S["sym"], 1, r"\text{simulation}")
