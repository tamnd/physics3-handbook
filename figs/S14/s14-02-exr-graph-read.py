"""S14, Chapter 2, fig:vel-exr-graph-read. The position-time graph of a cyclist on a straight path, made up of
straight parts through (0, 10), (5, 40), (8, 40) and (10, 30), in seconds and metres (exr:vel-graph-read). From 0 to
10 s the displacement is +20 m, the distance 40 m and the average velocity +2.0 m/s.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = [0, 5, 8, 10]
X = [10, 40, 40, 30]
DX = X[-1] - X[0]
S = sum(abs(b - a) for a, b in zip(X, X[1:]))
assert (DX, S, DX / (T[-1] - T[0])) == (20, 40, 2.0)

ALT = ("A graph of position x from 0 to 50 metres against time t from 0 to 10 seconds, with a light grid every "
       "second and every 5 metres. The line rises straight from 10 m at 0 s to 40 m at 5 s, stays flat at 40 m to "
       "8 s, and falls straight to 30 m at 10 s.")


@figure("s14-02-exr-graph-read", size=(4.6, 2.5), aspect="auto", alt=ALT)
def graph_read(c):
    f = ph.Frame(c, (0, 10), (0, 50))
    f.axes("t", "x", "s", "m", xticks=range(11), yticks=range(0, 51, 5),
           yticklabels=[str(k) if k % 10 == 0 else "" for k in range(0, 51, 5)])
    c.path(f.pts(T, X), color="accent", width=style.CURVE)
