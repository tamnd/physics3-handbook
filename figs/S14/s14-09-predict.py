"""S14, Chapter 9, fig:wgt-predict (index.md). Blank axes for the Predict: the reading of a bathroom scale (kg) against
the time (s) for a ride up in a lift. Three parts of the ride, split by thin vertical lines: starts up, moves up
steadily, stops. A dashed line marks the reading at rest, 60.0 kg (the person of fig:wgt-opening). No curve: the
reader sketches it.
"""

from _s14_09a import LIFT_READ

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Empty axes. The horizontal axis is the time t in seconds, with no numbers. The vertical axis is the reading "
       "of the scale in kilograms, with one tick marked 60.0. A dashed horizontal line at 60.0 is marked at rest. "
       "Two thin vertical lines split the time into three parts, named starts up, moves up steadily and stops.")


@figure("s14-09-predict", size=(4.3, 1.9), aspect="auto", alt=ALT)
def predict(c):
    f = ph.Frame(c, (0.0, 10.0), (40.0, 80.0), box=(0.0, 0.0, 3.8, 1.5))
    f.axes("t", "", "s", "", xticks=[], yticks=[60.0], yticklabels=[LIFT_READ[1].split()[0]], grid=False, over=0.15)
    c.text(tuple(f(0.0, 80.0) + (0.0, 0.25)), "reading (kg)", pos="right", gap=4)
    c.path([tuple(f(0.0, 60.0)), tuple(f(10.0, 60.0))], color="muted", width=style.CTRL, dash="dashed")
    c.text(tuple(f(10.0, 60.0)), "at rest", pos="above left", gap=3)
    for t in (2.8, 7.2):
        c.path([tuple(f(t, 40.0)), tuple(f(t, 80.0))], color="muted", width=style.CONSTR)
    for t0, t1, name in ((0.0, 2.8, "starts up"), (2.8, 7.2, "moves up steadily"), (7.2, 10.0, "stops")):
        c.text(tuple(f((t0 + t1) / 2, 77.0)), name, pos="center")
