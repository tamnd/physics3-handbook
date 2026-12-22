"""S14, Chapter 3, fig:acc-rectangle. The area under a constant velocity: 12 m/s for 10 s (the steady part of
_s14_03a.TRIP). The rectangle is 12 m/s high and 10 s wide, and its area is the displacement, 120 m.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

V, T = 12.0, 10.0
assert V * T == 120.0

ALT = ("A graph of velocity v from 0 to 15 m/s against time t from 0 to 12 s. A flat line at 12 m/s runs from 0 to "
       "10 s, and the rectangle under it, down to the time axis, is shaded. Inside the rectangle is written 12 m/s "
       "× 10 s = 120 m.")


@figure("s14-03-rectangle", size=(4.6, 2.0), aspect="auto", alt=ALT)
def rectangle(c):
    f = ph.Frame(c, (0, 12), (0, 15))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 13, 2), yticks=range(0, 16, 3), over=(0.4, 1.2))
    c.region([f(0, 0), f(T, 0), f(T, V), f(0, V)])
    c.path([f(0, V), f(T, V)], color="accent", width=style.CURVE)
    c.helper(f(T, 0), f(T, V))
    c.label(f(T / 2, V / 2), r"12\,\mathrm{m/s} \times 10\,\mathrm{s} = 120\,\mathrm{m}", pos="center")
