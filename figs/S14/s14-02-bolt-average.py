"""S14, Chapter 2, fig:vel-bolt-average. Bolt's run in Berlin 2009 from the 10 m splits (BOLT_T in _s14_01.py, from
data/S14/berlin-2009-100m; Graubner and Nixdorf 2011).

(a) The position against the time from the gun, with the chord of each 10 m drawn: its slope is the average velocity
of that 10 m. The first chord starts at the push from the blocks, 0.146 s. (b) The average velocity of each 10 m as a
bar over its 10 m: 5.77 m/s for the first, 12.35 m/s for 60 to 70 m (the largest), 11.90 m/s for the last.
"""

from _s14_01 import BOLT_T, BOLT_X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V = [(BOLT_X[i + 1] - BOLT_X[i]) / (BOLT_T[i + 1] - BOLT_T[i]) for i in range(10)]
assert [f"{v:.1f}" for v in V] == ["5.8", "10.0", "11.1", "11.6", "12.0", "12.2", "12.3", "12.2", "12.2", "11.9"]
assert max(range(10), key=lambda i: V[i]) == 6

ALT = ("Two graphs side by side. Left: position x from 0 to 100 metres against time t from 0 to 10 seconds. Eleven "
       "points, from about 0.15 s at 0 m to 9.58 s at 100 m, are joined by straight accent segments, steep after the "
       "first two. Right: a bar graph of the average velocity in metres per second, from 0 to 14, against the "
       "position x from 0 to 100 metres. Ten bars, one for each 10 m: the first is a little under 6, the second "
       "10, and the others between 11 and 12.4, highest from 60 m to 70 m.")

BOX = (0.0, 0.0, 4.0, 3.0)


@figure("s14-02-bolt-average", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def bolt(a, b):
    fa = ph.Frame(a, (0, 10), (0, 100), box=BOX)
    fa.axes("t", "x", "s", "m", xticks=range(0, 11, 2), yticks=range(0, 101, 20))
    a.path(fa.pts(BOLT_T, BOLT_X), color="accent", width=style.CURVE)
    for t, x in zip(BOLT_T, BOLT_X):
        fa.point(t, x, r=1.9)
    fb = ph.Frame(b, (0, 100), (0, 14), box=BOX)
    fb.axes("x", r"\bar v", "m", "m/s", xticks=range(0, 101, 20), yticks=range(0, 15, 2))
    for i, v in enumerate(V):
        x0, x1 = BOLT_X[i], BOLT_X[i + 1]
        b.region([fb(x0, 0), fb(x1, 0), fb(x1, v), fb(x0, v)], color="accent", edge="accent", width=style.CONSTR)
