"""S14, Chapter 3, fig:acc-constant-changing. (a) A constant acceleration: the velocity-time graph of the car of
ex:acc-car (v = 2.5 t) is straight, with one slope triangle from 2 s to 6 s (10 m/s in 4 s). (b) A changing
acceleration: the made-up car of _s14_03a.soft_v speeds up hard at first and then less and less; the tangent at
P (6 s) has the slope 4/e = 1.47 m/s^2.
The tangent is drawn from 2 s to 12 s, where it has 9.3 and 24.0 m/s; the text reads it as 9 and 24 m/s, 1.5 m/s^2.
"""

from _s14_03a import CAR_A, soft_a, soft_v

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P = 6.0
T0, T1 = 2.0, 12.0
assert CAR_A * 6 - CAR_A * 2 == 10.0

ALT = ("Two graphs of velocity v against time t. Left: a straight line rises from 0 at 0 s to 20 m/s at 8 s, with a "
       "right triangle under it from 2 s to 6 s, marked Δt = 4 s along the bottom and Δv = 10 m/s along the right "
       "side. Right: a curve rises steeply from 0 at first and then less and less steeply, up to about 22 m/s at "
       "15 s. A point P on it at 6 s has a dashed straight line that touches the curve there, marked tangent.")


@figure("s14-03-constant-changing", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def graphs(ca, cb):
    f = ph.Frame(ca, (0, 8), (0, 20), box=(0.0, 0.0, 2.0, 1.6))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 9, 2), yticks=range(0, 21, 5))
    f.curve(lambda t: CAR_A * t, 0, 8)
    ca.path([f(2, 5), f(6, 5), f(6, 15)], color="ink", width=style.CTRL)
    ca.label(f(4, 5), r"\Delta t = 4\,\mathrm{s}", pos="below", gap=3, halo=True)
    ca.label(f(6, 10), r"\Delta v = 10\,\mathrm{m/s}", pos="right", gap=3)
    g = ph.Frame(cb, (0, 15), (0, 25), box=(0.0, 0.0, 2.0, 1.6))
    g.axes("t", "v", "s", "m/s", xticks=range(0, 16, 5), yticks=range(0, 26, 5))
    g.curve(soft_v, 0, 15)
    k, v = soft_a(P), soft_v(P)
    cb.path([g(T0, v + k * (T0 - P)), g(T1, v + k * (T1 - P))], color="ink", width=style.CTRL, dash="dashed")
    g.point(P, v, r=2.2)
    cb.label(g(P, v), "P", pos="above left", gap=3)
    cb.text(g(T1, v + k * (T1 - P)), "tangent", pos="below right")
