"""S14, Chapter 3, fig:acc-exr-graph-read. The velocity-time graph of a scooter for exr:acc-graph-read (made up):
from 2 m/s to 10 m/s in 4 s (a = 2 m/s^2), 10 m/s to 9 s, down to 4 m/s at 11 s (a = -3 m/s^2), then 4 m/s to 16 s.
Areas: 24, 50, 14 and 20 m, 108 m in all.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

PTS = [(0, 2), (4, 10), (9, 10), (11, 4), (16, 4)]
AREAS = [0.5 * (a[1] + b[1]) * (b[0] - a[0]) for a, b in zip(PTS, PTS[1:])]
assert AREAS == [24.0, 50.0, 14.0, 20.0] and sum(AREAS) == 108.0

ALT = ("A graph of velocity v from 0 to 12 m/s against time t from 0 to 16 s, with a grid. A straight line rises "
       "from 2 m/s at 0 s to 10 m/s at 4 s, stays at 10 m/s to 9 s, falls in a straight line to 4 m/s at 11 s, and "
       "stays at 4 m/s to 16 s.")


@figure("s14-03-exr-graph-read", size=(4.6, 2.1), aspect="auto", alt=ALT)
def graph(c):
    f = ph.Frame(c, (0, 17), (0, 12))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 17, 1), yticks=range(0, 13, 2), over=(0.5, 1.0),
           xticklabels=[str(t) if t % 2 == 0 else "" for t in range(17)])
    c.path(f.pts(*zip(*PTS)), color="accent", width=style.CURVE)
