"""S14, Chapter 2, fig:vel-exr-chord. A ball rolls up a slope and slows down: x = U t - A t^2 / 2 with U = 4 m/s and
A = 1 m/s^2, from 0 to 4 s (made-up motion, exr:vel-chords). The points at 0, 2 and 4 s are marked: x = 0, 6.0 m and
8.0 m. The chords from 0 to 2 s and from 2 to 4 s have the slopes 3.0 m/s and 1.0 m/s; the problem asks for them, so
the figure does not draw them.
"""

from phb.figlib import figure
from phb.figlib import physics as ph

U, A = 4.0, 1.0


def x(t):
    return U * t - A * t ** 2 / 2


assert (x(0), x(2), x(4)) == (0.0, 6.0, 8.0)

ALT = ("A graph of position x from 0 to 9 metres against time t from 0 to 4.5 seconds, with a light grid every half "
       "second and every metre. A curve rises steeply from the origin and bends over until it is flat at 8 m and 4 s. "
       "Three dots on the curve are at 0 s, 2 s and 4 s.")


@figure("s14-02-exr-chord", size=(4.4, 2.5), aspect="auto", alt=ALT)
def chord(c):
    f = ph.Frame(c, (0, 4.5), (0, 9))
    f.axes("t", "x", "s", "m", xticks=[k / 2 for k in range(10)], yticks=range(10),
           xticklabels=[str(k // 2) if k % 2 == 0 else "" for k in range(10)])
    f.curve(x, 0, 4, color="accent")
    for t in (0, 2, 4):
        f.point(t, x(t), r=2.2)
