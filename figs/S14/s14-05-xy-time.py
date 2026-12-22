"""S14, Chapter 5, fig:tdm-xy-time. The positions of ball B of fig:tdm-two-balls against the time, with the origin at
the edge of the table, the axis x across and the axis y up, and no air. (a) x = 1.5 t, a straight line with the slope
1.5 m/s. (b) y = -g t^2 / 2, the parabola of a fall from rest, which reaches the floor, y = -0.80 m, at 0.4039 s.
The dots are the nine flashes of fig:tdm-two-balls, every 0.05 s from 0 to 0.40 s (LAUNCH of _s14_05b).
"""

from _s14_05b import FLASH_TS, LAUNCH_H, LAUNCH_T, LAUNCH_V, launch_x, launch_y

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs side by side, both against the time t from 0 to 0.45 s. Left: the horizontal position x in "
       "metres from 0 to 0.7. A straight line rises from the origin to about 0.6 m at 0.4 s, with nine dots on it "
       "at equal steps, and a slope triangle marked slope = 1.5 m/s. Right: the vertical position y in metres "
       "from -0.8 to 0. A curve starts flat at 0 and bends down more and more steeply to -0.8 m at 0.4 s, with "
       "nine dots on it.")


@figure("s14-05-xy-time", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def xy_time(a, b):
    ts = [0, 0.1, 0.2, 0.3, 0.4]
    f = ph.Frame(a, (0, 0.45), (0, 0.7), box=(0.0, 0.0, 1.9, 1.6))
    f.axes("t", "x", "s", "m", xticks=ts, yticks=[0, 0.2, 0.4, 0.6])
    f.curve(lambda t: launch_x(t), 0, LAUNCH_T)
    for t in FLASH_TS:
        f.point(t, launch_x(t), r=2.2)
    p, q, r = f(0.1, launch_x(0.1)), f(0.3, launch_x(0.1)), f(0.3, launch_x(0.3))
    a.path([p, q, r], color="ink", width=style.CONSTR)
    a.label(q, rf"\text{{slope}} = {LAUNCH_V:g}\,\mathrm{{m/s}}", pos="below right", gap=3)
    g = ph.Frame(b, (0, 0.45), (-LAUNCH_H, 0), box=(0.0, 0.0, 1.9, 1.6))
    g.axes("t", "y", "s", "m", xticks=ts, yticks=[-0.8, -0.6, -0.4, -0.2, 0])
    g.curve(lambda t: launch_y(t) - LAUNCH_H, 0, LAUNCH_T)
    for t in FLASH_TS:
        g.point(t, launch_y(t) - LAUNCH_H, r=2.2)
