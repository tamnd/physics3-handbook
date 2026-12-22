"""S14, Chapter 3, fig:acc-exr-lift. The velocity-time graph of a lift for exr:acc-lift (made up), up positive.

Up: 0 to 2 m/s in 2 s, 2 m/s to 8 s, to rest at 10 s (area +16 m). At rest to 12 s. Down: to -2 m/s at 14 s, -2 m/s
to 16 s, to rest at 18 s (area -8 m). Displacement +8 m, distance travelled 24 m.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

PTS = [(0, 0), (2, 2), (8, 2), (10, 0), (12, 0), (14, -2), (16, -2), (18, 0)]
AREAS = [0.5 * (a[1] + b[1]) * (b[0] - a[0]) for a, b in zip(PTS, PTS[1:])]
assert sum(AREAS[:3]) == 16.0 and sum(AREAS[4:]) == -8.0

ALT = ("A graph of velocity v from -3 to 3 m/s against time t from 0 to 18 s, with the time axis across the middle "
       "and a grid. The line rises from 0 to 2 m/s at 2 s, stays at 2 m/s to 8 s, falls to 0 at 10 s, stays at 0 "
       "to 12 s, falls to -2 m/s at 14 s, stays at -2 m/s to 16 s, and rises to 0 at 18 s.")


@figure("s14-03-exr-lift", size=(4.6, 2.1), aspect="auto", alt=ALT)
def lift(c):
    f = ph.Frame(c, (0, 19), (-3, 3))
    f.axes("t", "v", "s", "m/s", xticks=range(2, 19, 2), yticks=range(-3, 4), xat=0, over=(0.5, 0.4))
    c.path(f.pts(*zip(*PTS)), color="accent", width=style.CURVE)
