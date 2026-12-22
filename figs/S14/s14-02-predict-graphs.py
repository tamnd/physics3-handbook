"""S14, Chapter 2, fig:vel-predict-graphs. Four position-time graphs for the "Predict" box of the chapter: which one
shows a walk away from a wall, a stop, and a walk back to the wall? The position x is measured from the wall.

(a) away, stop, away again (no walk back); (b) away and back with no stop; (c) away, stop, back to the wall, the right
answer (sec:vel-instantaneous); (d) away, stop, and a vertical drop to the wall, which needs no time at all. The axes
have no numbers, because the question is about the shape.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SHAPES = (
    [(0, 0), (4, 0.6), (6, 0.6), (10, 1.0)],
    [(0, 0), (5, 0.9), (10, 0)],
    [(0, 0), (4, 0.8), (6, 0.8), (10, 0)],
    [(0, 0), (4, 0.8), (7, 0.8), (7, 0), (10, 0)],
)
assert SHAPES[2][-1] == (10, 0)

ALT = ("Four small graphs of position x against time t, with no numbers. First: a rising line, a flat part, and a "
       "rising line again. Second: a rising line and then a falling line back to the time axis, with no flat part. "
       "Third: a rising line, a flat part, and a falling line back to the time axis. Fourth: a rising line, a flat "
       "part, a vertical drop to the time axis, and a flat part along the axis.")


@figure("s14-02-predict-graphs", size=(FULL, 1.45), panels=4, aspect="auto", alt=ALT)
def predict(*cs):
    for c, shape in zip(cs, SHAPES):
        f = ph.Frame(c, (0, 10), (0, 1.0), box=(0.0, 0.0, 2.6, 1.9))
        f.axes("t", "x", "", "", xticks=[], yticks=[], grid=False)
        c.path(f.pts(*zip(*shape)), color="accent", width=style.CURVE)
