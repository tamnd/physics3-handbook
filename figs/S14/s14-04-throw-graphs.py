"""S14, Chapter 4, fig:ffa-throw-graphs. The graphs of the ball of fig:ffa-throw, thrown up at 12 m/s with the axis y
up and the origin at the hand. (a) y = 12 t - g t^2 / 2: a parabola with its top of 7.34 m at 1.223 s, back to 0 at
2.446 s. (b) v_y = 12 - g t: one straight line from 12 m/s to -12 m/s, through zero at the top, with the slope -g
everywhere. The dots are the nine places of fig:ffa-throw, at steps of 0.3058 s.
"""

from _s14_04a import THROW_H, THROW_STEP, THROW_TAIR, THROW_TTOP, throw_v, throw_y

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = [k * THROW_STEP for k in range(9)]
assert abs(TS[4] - THROW_TTOP) < 1e-12 and abs(TS[8] - THROW_TAIR) < 1e-12

ALT = ("Two graphs side by side, both against the time t from 0 to 2.5 s. Left: the position y in metres from 0 to "
       "8. A curve rises from 0, flattens to a top of about 7.3 m at about 1.2 s, and falls back to 0 at about "
       "2.4 s, with nine dots on it at equal steps of time. Right: the velocity v_y in metres per second from -12 "
       "to 12, with the time axis at the bottom and a dashed line at 0. One straight line falls from 12 at 0 s "
       "through 0 at about 1.2 s, marked top, to -12 at about 2.4 s, with nine dots on it. A slope triangle on the "
       "line is marked slope = -g.")


@figure("s14-04-throw-graphs", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def throw_graphs(a, b):
    f = ph.Frame(a, (0, 2.6), (0, 8), box=(0.0, 0.0, 1.9, 1.6))
    f.axes("t", "y", "s", "m", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 2, 4, 6, 8])
    f.curve(throw_y, 0, THROW_TAIR)
    for t in TS:
        f.point(t, throw_y(t), r=2.2)
    a.helper(f(THROW_TTOP, THROW_H), f(THROW_TTOP, 0))
    g = ph.Frame(b, (0, 2.6), (-14, 14), box=(0.0, 0.0, 1.9, 1.6))
    g.axes("t", "v_y", "s", "m/s", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[-12, -6, 0, 6, 12])
    b.path([g(0, 0), g(2.6, 0)], color="ink", width=style.CONSTR, dash="dashed")
    g.curve(throw_v, 0, THROW_TAIR)
    for t in TS:
        g.point(t, throw_v(t), r=2.2)
    b.label(g(THROW_TTOP, 0), "top", pos="above right", gap=3, math=False)
    p, q, r = g(1.8, throw_v(1.8)), g(2.3, throw_v(1.8)), g(2.3, throw_v(2.3))
    b.path([p, q, r], color="ink", width=style.CONSTR)
    b.label(q, r"\text{slope} = -g", pos="above", gap=3)
