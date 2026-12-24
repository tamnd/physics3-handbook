"""S15, Chapter 4, fig:cen-exr-tracker (exr:cen-tracker). The height h of the bob above its lowest point at the
turning points on the side of release (TR_H of _s15_04c.py, simulated readings) against the number of full swings n,
0 to 10 in steps of 2, as blue points with error bars of 0.6 mm. No line: the reader draws it. The vertical axis runs
from 40 to 54 mm.
"""

from _s15_03a import COL_UG
from _s15_04c import TR_DH, TR_H, TR_N

from phb.figlib import figure
from phb.figlib import physics as ph

assert TR_N == (0, 2, 4, 6, 8, 10) and abs(TR_DH - 0.6e-3) < 1e-12

ALT = ("A graph of the height h in millimetres, from 40 to 54, against the number of full swings n, from 0 to 10. "
       "Six blue points with error bars fall almost in a straight line, from 52.4 mm at n = 0 to 42.0 mm at n = 10. "
       "The readings are simulated.")


@figure("s15-04-exr-tracker", size=(4.4, 2.4), alt=ALT)
def tracker(c):
    f = ph.Frame(c, (-0.8, 10.6), (40, 54), box=(0, 0, 3.8, 2.3))
    f.axes("n", "h", "", "mm", xticks=list(range(0, 11, 2)), yticks=[40, 42, 44, 46, 48, 50, 52, 54],
           over=(0.3, 0.3))
    hs = [1000 * h for h in TR_H]
    f.errorbars(list(TR_N), hs, yerr=[1000 * TR_DH] * len(hs), color=COL_UG, r=0.012)
    for n, h in zip(TR_N, hs, strict=True):
        f.point(n, h, color=COL_UG, r=2.2)
