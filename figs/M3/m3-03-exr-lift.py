"""M3, Chapter 3, fig:act-exr-lift. The ball of exr:act-lift, tossed up and caught after T = 0.80 s inside a lift
that speeds up upward at A = 1.5 m/s^2: its height above the hand, z' = ((g + A)/2) t (T - t), as the lift sees it
(ink), with the top 0.905 m; and the path for the same time in a lift at rest, z = (g/2) t (T - t), top 0.785 m
(dashed)."""

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, A = 0.80, 1.5
assert abs((k.G + A) * T ** 2 / 8 - 0.905) < 1e-3 and abs(k.G * T ** 2 / 8 - 0.785) < 1e-3
ALT = ("A graph of the height above the hand in metres, from 0 to 1, against the time from 0 to 0.8 seconds. A "
       "solid arch rises to about 0.9 metres and a dashed arch with the same ends rises to about 0.8 metres. An "
       "arrow marked A points up beside them.")


@figure("m3-03-exr-lift", size=(0.5 * FULL, 2.2), alt=ALT)
def lift(c):
    f = ph.Frame(c, (0, T), (0, 1.0), box=(0, 0, 3.0, 2.0))
    f.axes("t", "z'", xunit="s", yunit="m", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 0.5, 1])
    f.curve(lambda t: 0.5 * k.G * t * (T - t), 0, T, color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda t: 0.5 * (k.G + A) * t * (T - t), 0, T, color="ink", width=style.VECTOR)
    c.arrow(f(0.07, 0.55), f(0.07, 0.85), color="ink", width=style.CTRL, label="A", pos="right")
