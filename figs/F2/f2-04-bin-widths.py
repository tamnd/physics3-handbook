"""F2, Chapter 4, fig:dis-bin-widths. The 10 000 simulated accelerometer readings of _f2_04 as density estimates
n_j/(N Delta) in bins 0.0005, 0.002 and 0.01 m/s^2 wide, each with the normal density of the noise (centre 9.806
m/s^2, sigma 0.0127 m/s^2). The area of the bars is asserted to be the fraction of readings in the range, and the
narrow bins are asserted to scatter about the curve by more than the middle ones.
"""

import numpy as np

from _f2_04 import ACC, CENTRE, SIG, gauss, hbar

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

X0, X1 = 9.76, 9.85
WIDTHS = (0.0005, 0.002, 0.01)
EDGES = {w: np.round(np.arange(9.75, 9.86 + 1e-9, w), 4) for w in WIDTHS}
DENS = {w: np.histogram(ACC, bins=EDGES[w])[0] / (ACC.size * w) for w in WIDTHS}
for w in WIDTHS:
    assert abs((DENS[w] * w).sum() - np.mean((ACC >= 9.75) & (ACC < 9.86))) < 1e-9


def scatter(w):
    e = EDGES[w]
    c = (e[:-1] + e[1:]) / 2
    keep = np.abs(c - CENTRE) < SIG
    return float(np.sqrt(np.mean((DENS[w][keep] - np.array([gauss(x, CENTRE, SIG) for x in c[keep]])) ** 2)))


assert scatter(0.0005) > 1.5 * scatter(0.002)
PEAK = 1 / (SIG * np.sqrt(2 * np.pi))

ALT = ("Simulated data, in three panels, each a histogram of the same readings of acceleration from 9.76 m/s^2 to "
       "9.85 m/s^2 drawn as a density, with a smooth bell curve over it. (a) Narrow bars whose heights jump up "
       "and down around the curve. (b) Bars of medium width whose tops follow the curve closely. (c) Nine wide bars "
       "in steps: the tallest is lower than the peak of the curve, and the shape of the bell is hidden.")


@figure("f2-04-bin-widths", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def bin_widths(a, b, c):
    for cv, w, name in ((a, 0.0005, "bins 0.0005"), (b, 0.002, "bins 0.002"), (c, 0.01, "bins 0.01")):
        f = ph.Frame(cv, (X0, X1), (0, 45), box=(0, 0, 1.8, 1.8))
        f.axes("a", "", "m/s^2", "", xticks=(9.78, 9.82), yticks=(0, 20, 40), grid=False, over=0.08)
        if w == 0.01:
            for k, d in enumerate(DENS[w]):
                lo, hi = max(EDGES[w][k], X0), min(EDGES[w][k + 1], X1)
                if d > 0 and hi > lo:
                    hbar(cv, f, lo, hi, float(d), color="muted", k=0.45)
        else:
            steps = [f(X0, 0)]
            for k, d in enumerate(DENS[w]):
                lo, hi = max(EDGES[w][k], X0), min(EDGES[w][k + 1], X1)
                if hi > lo:
                    steps += [f(lo, float(d)), f(hi, float(d))]
            steps.append(f(X1, 0))
            cv.polygon(steps, color="muted", width=style.CTRL, fill=tint("muted", 0.45))
        f.curve(lambda x: gauss(x, CENTRE, SIG), X0, X1, color="accent", width=style.CURVE)
        cv.caption = name
