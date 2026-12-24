"""S15, Chapter 4, fig:cen-exr-bounces (exr:cen-bounces). The height h of the drop (n = 0) and of the tops of the first
four rebounds (n = 1 to 4) of the tennis ball, BN_H of _s15_04c.py (simulated readings), as blue points with error
bars of 0.01 m, smaller than the dots. The vertical axis runs from 0 to 2.2 m.
"""

from _s15_03a import COL_UG
from _s15_04c import BN_H

from phb.figlib import figure
from phb.figlib import physics as ph

assert BN_H == (2.00, 1.48, 1.10, 0.81, 0.60)

ALT = ("A graph of the height h in metres, from 0 to 2.2, against the number of the rebound n, from 0 to 4. Five blue "
       "points fall from 2.00 m at n = 0 to 1.48, 1.10, 0.81 and 0.60 m at n = 1 to 4. Each fall is smaller than the "
       "one before. The readings are simulated.")


@figure("s15-04-exr-bounces", size=(4.2, 2.3), alt=ALT)
def bounces(c):
    f = ph.Frame(c, (-0.4, 4.4), (0, 2.2), box=(0, 0, 3.6, 2.2))
    f.axes("n", "h", "", "m", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1.0, 1.5, 2.0], over=(0.3, 0.3))
    ns = list(range(len(BN_H)))
    f.errorbars(ns, BN_H, yerr=[0.01] * len(ns), color=COL_UG, r=0.012)
    for n, h in zip(ns, BN_H, strict=True):
        f.point(n, h, color=COL_UG, r=2.2)
