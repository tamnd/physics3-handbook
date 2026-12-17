"""M1, Chapter 1, fig:two-frames. A passenger walks forward in a moving train: the position in two frames.

The train moves at 20 m/s along the track. The passenger walks at 1.5 m/s toward the front of the train. In the
frame of the train the position grows by 1.5 m each second; in the frame of the ground it grows by 21.5 m each second.
Both start at x = 0 at t = 0. The graph runs to t = 4 s: 6 m in the train frame and 86 m in the ground frame.
"""

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style

U, W, TMAX = 20.0, 1.5, 4.0
assert (U + W) * TMAX == 86.0 and W * TMAX == 6.0

ALT = ("A graph of position against time from 0 to 4 seconds with two straight lines from the origin. The steep line "
       "is the position in the frame of the ground and ends at 86 metres. The nearly flat line is the position in "
       "the frame of the train and ends at 6 metres.")


@figure("m1-01-two-frames", size=(WIDE, 2.3), alt=ALT)
def frames(c):
    f = Frame(c, (0, 4.3), (0, 95), (0, 0, 8.5, 4.8))
    f.axes(ylabel="x\\,(\\mathrm{m})", xticks=[1, 2, 3, 4], yticks=[20, 40, 60, 80])
    c.curve([f(0, 0), f(TMAX, (U + W) * TMAX)], color="series1")
    c.curve([f(0, 0), f(TMAX, W * TMAX)], color="series2", dash="dashed")
    c.label(f(TMAX, (U + W) * TMAX), "\\text{ground frame}", pos="right", color="series1", size="footnotesize")
    c.label(f(TMAX, W * TMAX), "\\text{train frame}", pos="above", color="series2", size="footnotesize")
