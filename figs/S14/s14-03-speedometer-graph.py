"""S14, Chapter 3, fig:acc-speedometer-graph. The trip of fig:acc-trip-slopes read against a speedometer.

P (3 s) and R (18 s) both have v = 6 m/s, so the dial reads 21.6 km/h at both; Q (10 s) has 12 m/s, 43.2 km/h. The
graph shows what the dial cannot: at P the car speeds up, at R it slows down. The dials are drawn above their points.
"""

from _s14_03a import TRIP, dial, trip_v

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MARKS = [("P", 3.0), ("Q", 10.0), ("R", 18.0)]
KMH = [3.6 * trip_v(t) for _, t in MARKS]
assert [round(k, 1) for k in KMH] == [21.6, 43.2, 21.6]

ALT = ("Bottom: the graph of velocity v from 0 to 15 m/s against time t from 0 to 20 s of a trip that rises in a "
       "straight line to 12 m/s at 6 s, stays flat to 16 s and falls in a straight line to 0 at 20 s. Three points "
       "are marked: P at 3 s on the rising part, Q at 10 s on the flat part and R at 18 s on the falling part. Top: "
       "a speedometer dial from 0 to 80 km/h above each point, marked P, Q and R. The dials of P and R point to the "
       "same reading, about 22 km/h, and the dial of Q points to about 43 km/h.")


@figure("s14-03-speedometer-graph", size=(FULL, 2.9), alt=ALT)
def speedometer(c):
    f = ph.Frame(c, (0, 21), (0, 15), box=(0.0, 0.0, 4.4, 1.5))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 21, 2), yticks=range(0, 16, 3))
    c.path(f.pts(*zip(*TRIP)), color="accent", width=style.CURVE)
    for (name, t), kmh in zip(MARKS, KMH):
        p = f(t, trip_v(t))
        c.point(p, r=2.2)
        c.label(p, name, pos={"P": "below right", "Q": "below", "R": "left"}[name], gap=3)
        centre = (p[0], 2.25)
        c.helper(p + (0, 0.12), (p[0], centre[1] - 0.36))
        dial(c, centre, 0.3, kmh)
        c.label((p[0] + 0.33, centre[1] + 0.25), name, pos="right", gap=2)
