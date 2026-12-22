"""S14, Chapter 2, fig:vel-story-graph. The position-time graph of a walk away, a stop and a walk back (made up).

WALK in _s14_02b.py: away from the gate to 30 m in 20 s (1.5 m/s), a stop of 10 s (0), and back to the gate in 15 s
(-2.0 m/s, ex:vel-straight-slope). The velocity of each straight part is written beside it.
"""

from _s14_02b import WALK, WALK_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

NAMES = [r"v = 1.5\,\mathrm{m/s}", r"v = 0", r"v = -2.0\,\mathrm{m/s}"]
assert WALK_V == [1.5, 0.0, -2.0]

ALT = ("A graph of position x from 0 to 35 metres against time t from 0 to 50 seconds. A straight line rises from 0 m "
       "at 0 s to 30 m at 20 s and is marked v = 1.5 m/s. A flat line at 30 m runs from 20 s to 30 s and is marked "
       "v = 0. A straight line falls from 30 m at 30 s to 0 m at 45 s and is marked v = -2.0 m/s.")


@figure("s14-02-story-graph", size=(4.6, 2.4), aspect="auto", alt=ALT)
def story(c):
    f = ph.Frame(c, (0, 50), (0, 35))
    f.axes("t", "x", "s", "m", xticks=range(0, 51, 10), yticks=range(0, 36, 10))
    c.path(f.pts(*zip(*WALK)), color="accent", width=style.CURVE)
    for (a, b), name, pos in zip(zip(WALK, WALK[1:]), NAMES, ("above left", "above", "above right")):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        c.label(f(*m), name, pos=pos, gap=4)
    for p in WALK[1:3]:
        c.helper(f(p[0], 0), f(*p))
