"""S15, Chapter 7, fig:mom-parked (ex:mom-parked), the positive direction to the right. A car of 1500 kg at 50 km/h
(13.9 m/s) hits a parked car of 1000 kg that faces it, and the two lock together and move on at 8.3 m/s (typical
values, not a real crash). Two rows, before and after; the fronts that meet are shaded (the crumple zones), folded
after the hit. The velocities are open arrows at 0.05 units for each m/s.
"""

from _s15_03a import open_arrow
from _s15_06a import crash_car, positive
from _s15_07a import C_V, C_VP

from phb.figlib import figure
from phb.figlib import physics as ph

KV, S1, S2 = 0.05, 1.3, 1.2
YB, YA = 1.45, 0.0
CR = 0.07                       # the crush of each front after the hit, a fraction of the length
assert f"{C_V:.1f}" == "13.9" and f"{C_VP:.1f}" == "8.3"

ALT = ("Two rows. In the top row a car on the left moves to the right with an open arrow v 1 = 13.9 m/s toward a "
       "parked car that faces it, marked v 2 = 0. The fronts of both cars are shaded. In the bottom row the two "
       "cars touch front to front with their shaded fronts folded, and a shorter open arrow above them, marked "
       "v prime = 8.3 m/s, points to the right. A thin arrow, marked positive, points to the right.")


@figure("s15-07-parked", size=(4.4, 2.4), alt=ALT)
def parked(c):
    ph.ground(c, -0.1, 4.3, YB)
    f1 = crash_car(c, 0.1, YB, s=S1)
    f2 = crash_car(c, 4.1, YB, s=S2, facing=-1)
    ya = YB + 0.85
    open_arrow(c, (f1 - 0.95, ya), (f1 - 0.95 + KV * C_V, ya))
    c.label((f1 - 0.95 + KV * C_V / 2, ya + 0.08), r"v_1 = 13.9\,\mathrm{m/s}", pos="above", gap=3)
    c.label(((f2 + 4.1) / 2, ya - 0.06), "v_2 = 0", pos="above", gap=0)
    positive(c, ((f1 + f2) / 2 - 0.3, YB + 0.3), 0.6)

    ph.ground(c, -0.1, 4.3, YA)
    rear1 = 0.75
    f1 = crash_car(c, rear1, YA, s=S1, crush=CR)
    rear2 = f1 + S2 * (1 - CR)
    crash_car(c, rear2, YA, s=S2, crush=CR, facing=-1)
    ya = YA + 0.85
    open_arrow(c, (f1 - KV * C_VP / 2, ya), (f1 + KV * C_VP / 2, ya))
    c.label((f1, ya + 0.08), r"v' = 8.3\,\mathrm{m/s}", pos="above", gap=3)
