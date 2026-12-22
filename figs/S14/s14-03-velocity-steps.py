"""S14, Chapter 3, fig:acc-velocity-steps. The velocity of the car of ex:acc-car at each whole second.

The car speeds up from rest at a steady 2.5 m/s^2 (_s14_03a.CAR), so its velocity grows by 2.5 m/s in each second:
0, 2.5, 5.0, ..., 20 m/s at 0, 1, ..., 8 s. Each bar is the velocity at one second; one step is marked.
"""

from _s14_03a import CAR_A, CAR_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

TS = list(range(int(CAR_T) + 1))
VS = [CAR_A * t for t in TS]
assert VS[-1] == 20.0 and VS[4] - VS[3] == 2.5

ALT = ("A bar chart of velocity v from 0 to 20 m/s against time t from 0 to 8 s. There is one thin bar at each "
       "whole second, and each bar is 2.5 m/s taller than the one before it, from 0 at 0 s to 20 m/s at 8 s. "
       "Between the bars at 5 s and 6 s a small step is marked +2.5 m/s.")


@figure("s14-03-velocity-steps", size=(4.6, 2.2), aspect="auto", alt=ALT)
def steps(c):
    f = ph.Frame(c, (0, 8.6), (0, 20))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 9), yticks=range(0, 21, 5), over=(0.3, 1.6))
    for t, v in zip(TS, VS):
        if v > 0:
            c.region([f(t - 0.18, 0), f(t + 0.18, 0), f(t + 0.18, v), f(t - 0.18, v)], k=0.55, edge="accent",
                     width=style.AXIS)
    c.helper(f(5.18, VS[5]), f(6.3, VS[5]))
    c.arrow(f(6.3, VS[5]), f(6.3, VS[6]), color="ink", width=style.VECTOR, both=True)
    c.label(f(6.3, VS[6]), r"+2.5\,\mathrm{m/s}", pos="above left", gap=3)
