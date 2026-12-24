"""S15, Chapter 5, fig:pwr-bolt (ex:pwr-bolt), from data/S14/berlin-2009-100m (graubner2011). Bolt's kinetic
energy at the middle of each 10 m of the Berlin final of 2009, against the time after his push: K = m v^2 / 2 with
the mean speed of the split and the mass 94 kg of S14 ex:snd-bolt (BO_* of _s15_05a.py). The error bars come from
the 0.02 s of the split times alone (the mass is an estimate with no stated uncertainty). A dashed line from the
start to the first point has the slope of the mean power of ex:pwr-bolt.
"""

from _s15_03a import COL_K
from _s15_05a import BO_DK, BO_K, BO_MID

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert len(BO_K) == 10 and max(BO_K) < 8000

ALT = ("A graph of kinetic energy K in kilojoules, from 0 to 8, against the time t after the push in seconds, from "
       "0 to 10. Ten dots with error bars: the first at about 0.9 seconds and 1.6 kilojoules, the second at about "
       "2.2 seconds and 4.7 kilojoules, then rising more slowly to about 7 kilojoules near 5 to 8 seconds, and "
       "about 6.7 kilojoules at 9 seconds. The error bars grow from very small at the first dot to about half a "
       "kilojoule. A dashed line runs from the origin to the first dot and is labelled mean power.")


@figure("s15-05-bolt", size=(4.2, 2.1), alt=ALT)
def bolt(c):
    f = ph.Frame(c, (0, 10), (0, 8), box=(0, 0, 4.4, 2.2))
    f.axes("t", "K", "s", "kJ", xticks=range(0, 11), yticks=range(0, 9, 2), over=(0.25, 0.25))
    ks = [k / 1000 for k in BO_K]
    c.path([f(0, 0), f(BO_MID[0], ks[0])], color="ink", width=style.CTRL, dash="dashed")
    c.text(f(0.95, 0.75), "mean power", pos="right")
    f.errorbars(BO_MID, ks, yerr=[d / 1000 for d in BO_DK], color=COL_K, r=1.8)
