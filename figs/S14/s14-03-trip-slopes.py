"""S14, Chapter 3, fig:acc-trip-slopes. The velocity-time graph of a trip with three parts (_s14_03a.TRIP): a car
speeds up from rest to 12 m/s in 6 s, keeps 12 m/s for 10 s, and brakes to rest in 4 s. The slope of each straight
part, written beside it, is its acceleration: 2, 0 and -3 m/s^2.
"""

from _s14_03a import TRIP, TRIP_A

from phb.figlib import figure, style
from phb.figlib import physics as ph

NAMES = [r"a = 2\,\mathrm{m/s^2}", r"a = 0", r"a = -3\,\mathrm{m/s^2}"]
assert TRIP_A == [2.0, 0.0, -3.0]

ALT = ("A graph of velocity v from 0 to 15 m/s against time t from 0 to 20 seconds. A straight line rises from 0 at "
       "0 s to 12 m/s at 6 s and is marked a = 2 m/s². A flat line at 12 m/s runs from 6 s to 16 s and is marked "
       "a = 0. A straight line falls from 12 m/s at 16 s to 0 at 20 s and is marked a = -3 m/s².")


@figure("s14-03-trip-slopes", size=(4.6, 2.1), aspect="auto", alt=ALT)
def trip(c):
    f = ph.Frame(c, (0, 21), (0, 15))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 21, 2), yticks=range(0, 16, 3), over=(0.6, 1.2))
    c.path(f.pts(*zip(*TRIP)), color="accent", width=style.CURVE)
    for p, name, pos in zip(((4.5, 9), (11, 12), (18, 6)), NAMES, ("above left", "above", "above right")):
        c.label(f(*p), name, pos=pos, gap=4)
    for p in TRIP[1:3]:
        c.helper(f(p[0], 0), f(*p))
