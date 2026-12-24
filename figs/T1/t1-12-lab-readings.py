"""T1, Chapter 12, fig:phs-lab-readings. The simulated readings of lab:phs-syringe-boil, tbl:phs-lab-boil.

The readings are simulated: the water in the syringe 0.9 K cooler than the jar, its vapour pressure from
ps_wagner of _t1_12 [@wagner2002], the same as the NIST data [@lemmon2026], and a random error of 0.4 percent in
each pressure. (a) The pressure at the first bubbles against the temperature of the jar, as dots, and the vapour
pressure of the data as a line. (b) ln(p/kPa) against 1000/T with T from the jar, and the least-squares line, whose
slope -5006(36) K gives L = 2.31(2) MJ/kg with R/M = 461.52 J/(kg K): asserted, with the mean ratio 0.964 of the
readings to the data.
"""

import math

from _t1_12 import MW, R, ps_wagner

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

JAR = [90.2, 87.7, 85.1, 82.6, 80.2, 77.9]
P = [67.94, 62.13, 56.01, 50.68, 46.27, 41.95]
RATIO = [p / (ps_wagner(t + 273.15) / 1e3) for t, p in zip(JAR, P)]
assert round(sum(RATIO) / 6, 3) == 0.964
XS = [1000 / (t + 273.15) for t in JAR]
YS = [math.log(p) for p in P]
FIT = ph.linear_fit(XS, YS)
assert round(FIT.slope * 1000) == -5006 and round(FIT.slope_err * 1000) == 36
assert round(-FIT.slope * 1000 * R / MW / 1e6, 2) == 2.31

ALT = ("Simulated readings, two graphs. (a) The pressure in kilopascals against the temperature of the jar in "
       "degrees Celsius, from 76 to 92. A rising curve, the vapour pressure of the data, goes from about 40 "
       "kilopascals at 76 degrees to about 76 at 92. Six dots, from 41.95 kilopascals at 77.9 degrees to 67.94 at "
       "90.2 degrees, follow the curve a little below it. (b) The natural logarithm of the pressure in kilopascals "
       "against 1000 over the temperature in kelvin, from 2.74 to 2.86. The six dots fall along a straight line "
       "from 4.22 at 2.752 to 3.74 at 2.849.")


@figure("t1-12-lab-readings", size=(FULL, 2.3), panels=2, alt=ALT)
def lab_readings(a, b):
    f = ph.Frame(a, (76, 92), (35, 80), box=(0, 0, 2.0, 1.6))
    f.axes(r"\theta", "p", r"^\circ\mathrm{C}", r"\mathrm{kPa}", xticks=[76, 80, 84, 88, 92],
           yticks=[40, 50, 60, 70, 80], grid=True, over=0.12)
    f.curve(lambda t: ps_wagner(t + 273.15) / 1e3, 76, 92, color="series1")
    for t, p in zip(JAR, P):
        f.point(t, p, color="series5", r=1.9)
    a.label(f(88.6, ps_wagner(361.75) / 1e3), r"p_\mathrm{s}", pos="above left", gap=3)
    a.caption = "pressure"
    g = ph.Frame(b, (2.74, 2.86), (3.7, 4.3), box=(0, 0, 2.0, 1.6))
    g.axes(r"10^3/T", r"\ln(p/\mathrm{kPa})", "", "", xticks=[2.74, 2.78, 2.82, 2.86],
           yticks=[3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3], grid=True, over=0.12)
    g.curve(lambda x: FIT(x), 2.745, 2.855, color="series1", width=style.VECTOR)
    for x, y in zip(XS, YS):
        g.point(x, y, color="series5", r=1.9)
    b.caption = "the line"
