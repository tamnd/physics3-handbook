"""S14, Chapter 3, fig:acc-exr-match. Three velocity-time graphs (a) to (c) and three position-time graphs (d) to (f)
for exr:acc-match, with no numbers. Each object starts at x = 0 at t = 0.

(a) v constant and positive: x straight, panel (e). (b) v = k t from rest: x = k t^2 / 2, bending up, panel (f).
(c) v falls in a straight line to 0: x rises and flattens, with a flat tangent at the end, panel (d).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VT = [lambda t: 0.6, lambda t: 0.9 * t, lambda t: 0.9 * (1 - t)]
XT = [lambda t: 0.9 * (t - t * t / 2) / 0.45, lambda t: 0.9 * t, lambda t: 0.9 * t * t]
assert abs(XT[0](1.0) - 1.0) < 1e-12

ALT = ("Six small graphs with no numbers. Top row, velocity v against time t: (a) a flat line above the time axis; "
       "(b) a straight line that rises from 0; (c) a straight line that falls to 0 at the end. Bottom row, position "
       "x against time t, each starting at 0: (d) a curve that rises and flattens at the end; (e) a straight line "
       "that rises; (f) a curve that starts flat and bends upward.")


@figure("s14-03-exr-match", size=(4.6, 2.6), panels=6, cols=3, aspect="auto", alt=ALT)
def match(*cs):
    for i, c in enumerate(cs):
        f = ph.Frame(c, (0, 1), (0, 1), box=(0.0, 0.0, 1.0, 0.75))
        f.axes("t", "v" if i < 3 else "x", "", "", xticks=[], yticks=[], grid=False, over=0.12)
        f.curve(VT[i] if i < 3 else XT[i - 3], 0, 1)
