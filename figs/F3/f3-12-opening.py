"""F3, Chapter 12, fig:fod-opening. A mug of coffee cools in a room at 20 C.

(a) A mug with a probe thermometer in the coffee, and steam above it. (b) The temperature of the coffee against the
time, from 0 to 60 min: the curve of Newton's law of cooling, eq:fod-cooling-solution, through the two readings of
ex:fod-coffee, 80 C at 0 min and 60 C at 10 min (ink dots), with the time constant 24.663 min of _f3_12 (accent); the
room at 20 C (muted, dashed) and the level 40 C (muted, dotted), which the curve meets at 27.10 min (asserted).
"""

import math

import numpy as np
from _f3_12 import TA, TAU, cooling

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

T40 = TAU * math.log(3)
assert round(T40, 2) == 27.10 and round(float(cooling(10.0)), 9) == 60.0

ALT = ("(a) A drawing of a mug of coffee with a handle on the right, steam rising from it and the probe of a "
       "thermometer dipped into the coffee. (b) A graph of the temperature of the coffee against the time from 0 to 60 "
       "minutes. Two dots mark the readings, 80 degrees at the start and 60 degrees after 10 minutes. A smooth curve "
       "through them falls steeply at first and then more and more slowly, toward a dashed level at 20 degrees, the "
       "room. A dotted level at 40 degrees crosses the curve between 25 and 30 minutes.")


@figure("f3-12-opening", size=(FULL, 2.3), panels=2, ratios=(0.62, 1.38), share=False, alt=ALT)
def opening(a, b):
    a.view(-0.25, 1.75, -0.15, 2.35)
    a.rounded_rect(0.0, 0.0, 1.2, 1.3, 0.1, color="ink", width=style.CURVE)
    a.polygon([(0.04, 1.05), (1.16, 1.05), (1.16, 0.06), (0.04, 0.06)], color=None, fill=tint("accent", 0.8))
    a.segment((0.04, 1.05), (1.16, 1.05), color="ink", width=style.CONSTR)
    a.arc((1.2, 0.68), 0.3, -75, 75, color="ink", width=style.CURVE)
    for x0 in (0.3, 0.6):
        y = np.linspace(1.4, 2.05, 40)
        a.path(np.stack([x0 + 0.06 * np.sin((y - 1.4) * 14), y], 1), color="muted", width=style.CTRL)
    a.segment((0.95, 0.35), (1.05, 2.0), color="ink", width=style.VECTOR)
    a.rounded_rect(0.88, 1.95, 1.5, 2.3, 0.05, color="ink", width=style.VECTOR, fill="white")
    a.caption = "a mug in a room"

    f = ph.Frame(b, (0, 60), (0, 90), box=(0, 0, 3.0, 1.75))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 20, 40, 60, 80], grid=False)
    b.segment(f(0, TA), f(60, TA), color="muted", width=style.CTRL, dash="dashed")
    b.segment(f(0, 40), f(60, 40), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda t: float(cooling(t)), 0, 60, color="accent")
    f.point(0, 80, r=2.0)
    f.point(10, 60, r=2.0)
    b.text(f(52, TA - 2), "room", pos="below")
    b.caption = "its temperature"
