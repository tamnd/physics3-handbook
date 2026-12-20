"""M2, Chapter 9, fig:fou-parseval. The share of the mean power of the square wave in each harmonic,
2|c_n|^2/A^2 = 8/(pi^2 n^2) for odd n (bars), and the share in all the harmonics up to n (dots), which tends to 1."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("Bars at the odd harmonics 1 to 15 of a square wave. The bar of the fundamental reaches 0.81, the bar of the "
       "third harmonic 0.09, and the others are smaller still. Dots joined by a line show the running total: 0.81, "
       "0.90, 0.93, 0.95, and then slowly closer to the dashed line at 1.")


@figure("m2-09-parseval", size=(WIDE, 2.4), alt=ALT)
def parseval(c):
    n = np.arange(1, 16, 2)
    share = 8 / (np.pi ** 2 * n ** 2)
    cum = np.cumsum(share)
    assert abs(cum[0] - 0.8106) < 1e-4 and abs(cum[1] - 0.9006) < 1e-4 and abs(cum[2] - 0.9331) < 1e-4
    fr = ph.Frame(c, (0, 16), (0, 1.1), box=(0, 0, 6, 3))
    fr.axes("n", "\\text{share}", xticks=list(n), yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], grid=False)
    fr.curve((np.array([0, 16]), np.array([1, 1])), color="muted", width=style.CTRL, dash="dashed")
    for k, s in zip(n, share):
        c.polygon([fr(k - 0.35, 0), fr(k + 0.35, 0), fr(k + 0.35, s), fr(k - 0.35, s)], fill="ink", color=None)
    fr.curve((n, cum), color="accent", width=style.VECTOR)
    for k, s in zip(n, cum):
        fr.point(k, s, color="accent")
    c.label(fr(3, share[1]), "\\text{each harmonic}", pos="above right", gap=4)
    c.label(fr(9, cum[4]), "\\text{all up to } n", pos="below", color="accent", gap=5)
