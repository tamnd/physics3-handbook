"""S14, Chapter 3, fig:acc-exr-stop-graph. The velocity-time graph of a stop, for exr:acc-stop-graph (made up).

A car at 20 m/s: the driver reacts for 0.8 s at a steady speed, then the car slows at a steady rate and stops at
4.8 s. The answers: thinking distance 16 m, deceleration 5.0 m/s^2, braking distance 40 m, stopping distance 56 m.
"""

from phb.figlib import figure
from phb.figlib import physics as ph

V, TR, TS = 20.0, 0.8, 4.8
assert V * TR == 16 and V / (TS - TR) == 5 and 0.5 * V * (TS - TR) == 40

ALT = ("A graph of velocity v from 0 to 25 m/s against time t from 0 to 5 s. The line is flat at 20 m/s from 0 to "
       "0.8 s and then falls in a straight line to zero at 4.8 s.")


@figure("s14-03-exr-stop-graph", size=(4.4, 1.8), aspect="auto", alt=ALT)
def stop(c):
    f = ph.Frame(c, (0, 5.4), (0, 25))
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.8, 1, 2, 3, 4, 4.8, 5], yticks=[0, 5, 10, 15, 20, 25],
           xticklabels=["0", "0.8", "", "2", "3", "4", "4.8", ""], over=(0.15, 2))
    f.curve(([0, TR, TS], [V, V, 0]), color="accent")
