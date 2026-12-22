"""S14, Chapter 3, fig:acc-trip-areas. The displacement of the trip of fig:acc-trip-slopes from three areas
(ex:acc-trip-areas): a triangle of 36 m, a rectangle of 120 m and a triangle of 24 m, 180 m in all.
"""

from _s14_03a import TRIP, TRIP_AREAS

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert TRIP_AREAS == [36.0, 120.0, 24.0]

ALT = ("The graph of velocity v against time t of the trip that rises in a straight line to 12 m/s at 6 s, stays at "
       "12 m/s to 16 s and falls in a straight line to 0 at 20 s. The area under it is split by two dashed lines at "
       "6 s and 16 s into a triangle marked 36 m, a rectangle marked 120 m and a triangle marked 24 m, shaded in "
       "two tints.")


@figure("s14-03-trip-areas", size=(4.6, 2.1), aspect="auto", alt=ALT)
def areas(c):
    f = ph.Frame(c, (0, 21), (0, 15))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 21, 2), yticks=range(0, 16, 3), over=(0.6, 1.2))
    (t0, _), (t1, v1), (t2, _), (t3, _) = TRIP
    c.region([f(t0, 0), f(t1, 0), f(t1, v1)], k=0.7)
    c.region([f(t1, 0), f(t2, 0), f(t2, v1), f(t1, v1)], color="muted", k=0.75)
    c.region([f(t2, 0), f(t3, 0), f(t2, v1)], k=0.7)
    c.path(f.pts(*zip(*TRIP)), color="accent", width=style.CURVE)
    for t in (t1, t2):
        c.helper(f(t, 0), f(t, v1))
    for (tx, vy), a in zip(((4.0, 4.0), (11.0, 6.0), (17.3, 4.0)), TRIP_AREAS):
        c.label(f(tx, vy), rf"{a:.0f}\,\mathrm{{m}}", pos="center")
