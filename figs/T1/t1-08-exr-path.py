"""T1, Chapter 8, fig:ent-exr-path. A third path from A to B: a reversible adiabat to 5.0 L, then warming at that volume.

0.10 mol of air with gamma = 1.40 from A (300 K, 2.5 L). The adiabat ends at C, 5.0 L and 300 K/2^0.4 = 227.4 K, so
37.8 kPa. The warming to B, 450 K, takes 2.0785 x 222.6 = 462.8 J and gives 2.0785 ln(450/227.4) = 1.419 J/K, the sum
of the two other paths, which are drawn thin. Asserted: these numbers.
"""

import math

from _t1_08 import CV, GAMMA, N, P1, P2, PA, PB, R, S_ROOM, S_WARM, TA, TB, VA, VB, mid_arrow

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TC = TA * (VA / VB) ** (GAMMA - 1)
PC = N * R * TC / VB
assert round(TC, 1) == 227.4 and round(PC, 1) == 37.8 and round(CV * (TB - TC), 1) == 462.8
assert math.isclose(CV * math.log(TB / TC), S_WARM + S_ROOM)

ALT = ("A p-V diagram with the volume from 0 to 6 litres and the pressure from 0 to 175 kilopascals. From A at 2.5 "
       "litres and 100 kilopascals an adiabat falls to C at 5.0 litres and 38 kilopascals. From C the path rises "
       "straight up to B at 75 kilopascals. Two thin grey paths from A to B are the isotherm of 300 kelvins with a "
       "short upright step, and a long upright step with the isotherm of 450 kelvins.")


@figure("t1-08-exr-path", size=(WIDE, 2.5), alt=ALT)
def exr_path(c):
    f = ph.Frame(c, (0, 6), (0, 175), box=(0, 0, 2.7, 2.0))
    f.axes("V", "p", "L", "kPa", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 50, 100, 150], grid=False, over=0.12)
    f.curve(lambda v: N * R * TA / v, VA, VB, color="muted", width=style.CTRL)
    f.curve(lambda v: N * R * TB / v, VA, VB, color="muted", width=style.CTRL)
    c.path([f(VA, PA), f(VA, P2)], color="muted", width=style.CTRL)
    adb = lambda v: PA * (VA / v) ** GAMMA
    f.curve(adb, VA, VB, color="accent", width=style.CURVE)
    c.path([f(VB, PC), f(VB, PB)], color="accent", width=style.CURVE)
    mid_arrow(c, f, (3.4, adb(3.4)), (3.6, adb(3.6)))
    mid_arrow(c, f, (VB, 59), (VB, 62))
    assert PC < P1 < PB
    for v, p, k, pos in ((VA, PA, "A", "left"), (VB, PB, "B", "right"), (VB, PC, "C", "below")):
        f.point(v, p, r=1.9, color="ink")
        c.label(f(v, p), k, pos=pos)
