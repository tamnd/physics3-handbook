"""M1, front matter, fig:m1-ready-graph. The velocity graph of the test "Are you ready?".

A car starts from rest, speeds up at a constant rate for 4 s to 12 m/s, keeps that speed to t = 10 s, and slows down
at a constant rate to rest at t = 16 s. The program checks the answers of the questions that use the graph: the
acceleration in the first 4 s, the distance in 16 s (the area under the graph) and the mean speed.
"""

from phb.figlib import FULL, figure

PTS = [(0, 0), (4, 12), (10, 12), (16, 0)]
area = sum((t1 - t0) * (v0 + v1) / 2 for (t0, v0), (t1, v1) in zip(PTS, PTS[1:]))
assert PTS[1][1] / PTS[1][0] == 3 and area == 132 and abs(area / 16 - 8.25) < 1e-12

ALT = ("A graph of velocity against time. The line rises straight from 0 at time 0 to 12 metres per second at 4 "
       "seconds, stays flat at 12 to 10 seconds, and falls straight to 0 at 16 seconds.")


@figure("m1-00-ready-graph", size=(FULL * 0.62, 1.9), aspect="auto", alt=ALT)
def ready(c):
    c.axes(0, 17, 0, 14, xlabel=r"t / \mathrm{s}", ylabel=r"v_x / (\mathrm{m/s})", xticks=[0, 2, 4, 6, 8, 10, 12, 14, 16],
           yticks=[0, 4, 8, 12], grid=True)
    c.path(PTS, color="accent", width=1.1)
