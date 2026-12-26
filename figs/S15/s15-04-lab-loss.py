"""S15, Chapter 4, fig:cen-lab-loss (ex:cen-lab-loss, sec:cen-track-lab). The energy of the pendulum at its
turning points on the side of release (LAB_TOPS of _s15_04b.py) against the number of full swings n, 0 to 10, as
blue points (the energy there is all U_g) with error bars of 0.8 mJ, the uncertainty of one turning point in the
text. The best straight line through them, E = 88.27 mJ - 1.548 mJ n, is drawn in ink. The vertical axis runs from
70 to 90 mJ.
"""

from _s15_03a import COL_UG
from _s15_04b import LAB_ICPT, LAB_SLOPE, LAB_TOPS

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{LAB_ICPT:.1f}" == "88.3" and f"{-LAB_SLOPE:.2f}" == "1.55" and len(LAB_TOPS) == 11

ALT = ("A graph of the energy E in millijoules, from 70 to 90, against the number of full swings n, from 0 to 10. "
       "Eleven blue points with short error bars fall from 88.7 millijoules at n = 0 to 72.8 millijoules at n = 10. "
       "A straight line runs close to all of them, from about 88.3 down to about 72.8 millijoules.")


@figure("s15-04-lab-loss", size=(4.6, 2.5), alt=ALT)
def lab_loss(c):
    f = ph.Frame(c, (0, 10), (70, 90), box=(0, 0, 5.2, 2.8))
    f.axes("n", "E", "", "mJ", xticks=list(range(11)), yticks=[70, 75, 80, 85, 90], over=(0.3, 0.3))
    c.path([f(0, LAB_ICPT), f(10, LAB_ICPT + 10 * LAB_SLOPE)], color="ink", width=style.CURVE)
    ns = [r[0] for r in LAB_TOPS]
    es = [r[4] for r in LAB_TOPS]
    f.errorbars(ns, es, yerr=[0.8] * len(ns), color=COL_UG, r=0.012)
    for n, e in zip(ns, es, strict=True):
        f.point(n, e, color=COL_UG, r=2.2)
