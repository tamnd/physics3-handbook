"""T1, Chapter 10, fig:fre-slope. The Helmholtz energy of a mole of an ideal gas at 298.15 K against its volume.

F - F1 = -RT ln(V/V1) with V1 = 24.8 L, where the pressure is 100 kPa. The tangent at 12.4 L has the slope
-RT/V = -200 J/L, the one at 24.8 L has -100 J/L, and 1 J/L = 1 kPa. Asserted: these slopes, also by a difference.
"""

import math

from _t1_10 import RT, V_BAR

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def f_of(v):
    return -RT * math.log(v / V_BAR) / 1000


HALF = V_BAR / 2
for v, s in ((HALF, -200), (V_BAR, -100)):
    assert abs(1000 * (f_of(v + 1e-4) - f_of(v - 1e-4)) / 2e-4 - s) < 1e-3
assert round(HALF, 1) == 12.4 and round(f_of(HALF), 2) == 1.72

ALT = ("A graph of the Helmholtz energy, from minus 2 to 4 kilojoules, against the volume, from 0 to 40 litres. The "
       "curve falls from 4 at 5 litres, steeply and then ever more gently, through 1.7 at 12.4 litres and 0 at 24.8 "
       "litres to minus 1.2 at 40 litres. A straight line touches it at each of the two marked points. The first has "
       "a slope of minus 200 joules per litre and the second one of minus 100 joules per litre.")


@figure("t1-10-slope", size=(WIDE, 2.8), alt=ALT)
def slope(c):
    f = ph.Frame(c, (0, 40), (-2, 4), box=(0, 0, 3.3, 2.3))
    f.axes("V", "F - F_1", "L", "kJ", xticks=[0, 10, 20, 30, 40], yticks=[-2, -1, 0, 1, 2, 3, 4], grid=True, over=0.12)
    f.curve(f_of, V_BAR * math.exp(-4000 / RT), 40, color="accent", width=style.CURVE)
    for v, s, lo, hi in ((HALF, -0.2, 3.5, 21), (V_BAR, -0.1, 13, 37)):
        c.path([f(x, f_of(v) + s * (x - v)) for x in (lo, hi)], color="ink", width=style.VECTOR)
        f.point(v, f_of(v), r=2.0, color="accent")
    c.label(f(HALF, f_of(HALF)), r"-200\,\mathrm{J/L}", pos="above right", gap=5)
    c.label(f(V_BAR, 0), r"-100\,\mathrm{J/L}", pos="above right", gap=5)
