"""T1, Chapter 13, fig:rgs-exr-inversion. The inversion curve of nitrogen, measured and from van der Waals.

The dots are the zeros of the Joule-Thomson coefficient on the isobars of nitrogen-isobars.csv [@lemmon2026]. The line
is p_r = 24 sqrt(3 T_r) - 12 T_r - 27 of exr:rgs-inversion-curve. Asserted: its top 306 bar at 379 K and its ends.
"""

import math

from _t1_13 import CRIT, Isobars

from phb.figlib import figure
from phb.figlib import physics as ph

N = Isobars()
TN, PN = CRIT["N2"]["Tc_K"], 10 * CRIT["N2"]["pc_MPa"]
DOTS = [(t, 10 * p) for p in sorted(N.p) for t in N.ends(p)]


def curve(t):
    return PN * (24 * math.sqrt(3 * t / TN) - 12 * t / TN - 27)


assert round(curve(3 * TN)) == 306 and round(3 * TN) == 379 and round(6.75 * TN) == 852 and round(0.75 * TN) == 95
assert abs(curve(6.75 * TN)) < 1e-9 and abs(curve(0.75 * TN)) < 1e-9

ALT = ("Pressure from 0 to 400 bar against temperature from 0 to 900 kelvin. The measured dots rise steeply from 100 "
       "kelvin to 380 bar at 234 kelvin and fall from 380 bar at 326 kelvin to zero at 607. The van der Waals line "
       "rises from zero at 95 kelvin to 306 bar at 379 and falls to zero at 852 kelvin.")


@figure("t1-13-exr-inversion", size=(4.6, 2.6), alt=ALT)
def inversion(c):
    f = ph.Frame(c, (0, 900), (0, 400), box=(0, 0, 3.4, 2.05))
    f.axes("T", "p", r"\mathrm{K}", r"\mathrm{bar}", xticks=[0, 200, 400, 600, 800], yticks=[0, 100, 200, 300, 400],
           over=0.12)
    f.curve(curve, 0.75 * TN, 6.75 * TN, color="series2")
    for q in DOTS:
        f.point(*q, color="series1", r=1.8)
    c.text(f(125, 330), "measured", pos="center", color="series1", size="footnotesize")
    c.text(f(690, 200), "van der Waals", pos="center", color="series2", size="footnotesize")
