"""F3, Chapter 12, fig:fod-predict. Two readings of a cooling mug, and the question of the next ten minutes.

The axes of the temperature (0 to 90 C) against the time (0 to 30 min), with the readings 80 C at 0 min and 60 C at
10 min of ex:fod-coffee (ink dots), the room at 20 C (muted, dashed), the straight line through the two readings
carried on to 20 min, where it gives 40 C (muted, dashed; asserted), and the time 20 min (dotted) with a question mark.
"""

from _f3_12 import T0, T10, TA

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

line = lambda t: T0 + (T10 - T0) * t / 10
assert line(20) == 40.0

ALT = ("A graph of the temperature of the coffee against the time from 0 to 30 minutes. Two dots mark 80 degrees at "
       "the start and 60 degrees at 10 minutes. A dashed straight line through the two dots goes on down to 40 "
       "degrees at 20 minutes. A dotted vertical line at 20 minutes carries a question mark. A dashed level at 20 "
       "degrees is the room.")


@figure("f3-12-predict", size=(WIDE, 2.1), alt=ALT)
def predict(c):
    f = ph.Frame(c, (0, 30), (0, 90), box=(0, 0, 3.0, 1.75))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 20, 40, 60, 80], grid=False)
    c.segment(f(0, TA), f(30, TA), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(0, T0), f(20, line(20)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(20, 0), f(20, 88), color="muted", width=style.CONSTR, dash="dotted")
    f.point(0, T0, r=2.0)
    f.point(10, T10, r=2.0)
    c.text(f(21.5, 75), "?", pos="right")
    c.text(f(25, TA + 1), "room", pos="above")
