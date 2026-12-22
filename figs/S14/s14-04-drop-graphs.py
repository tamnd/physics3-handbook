"""S14, Chapter 4, fig:ffa-drop-graphs. The graphs of the phone of fig:ffa-opening, with the axis y up and the origin
at the hand: (a) y = -g t^2 / 2, a parabola that bends down, from 0 to -1.0 m at the floor; (b) v_y = -g t, a straight
line through the origin with the slope -g, to -4.43 m/s at the floor, after 0.4515 s. The slope triangle of (b) runs
from 0.1 s to 0.3 s: the rise is -1.962 m/s in a run of 0.2 s.
"""

from _s14_04a import G, PHONE_H, PHONE_T, PHONE_V

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T0, T1 = 0.1, 0.3
assert f"{-G * (T1 - T0):.3f}" == "-1.962" and f"{-PHONE_V:.2f}" == "-4.43"

ALT = ("Two graphs side by side, both against the time t from 0 to 0.5 s, with the time axis at the bottom. Left: "
       "the position y in metres from -1.2 to 0. A curve starts flat at 0 and bends down more and more steeply to "
       "-1 at about 0.45 s, where a dashed line marks the floor. Right: the velocity v_y in metres per second from "
       "-5 to 0. A straight line falls from 0 at 0 s to about -4.4 at 0.45 s. A slope triangle on the upper side of the line, from "
       "0.1 s to 0.3 s, is marked slope = -g.")


@figure("s14-04-drop-graphs", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def drop_graphs(a, b):
    f = ph.Frame(a, (0, 0.5), (-1.2, 0), box=(0.0, 0.0, 1.9, 1.6))
    f.axes("t", "y", "s", "m", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-1.2, -0.8, -0.4, 0])
    f.curve(lambda t: -0.5 * G * t * t, 0, PHONE_T)
    a.path([f(0, -PHONE_H), f(0.5, -PHONE_H)], color="ink", width=style.CONSTR, dash="dashed")
    a.text(f(0.06, -PHONE_H), "floor", pos="above right")
    f.point(PHONE_T, -PHONE_H, r=2.2)
    g = ph.Frame(b, (0, 0.5), (-5, 0), box=(0.0, 0.0, 1.9, 1.6))
    g.axes("t", "v_y", "s", "m/s", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-5, -4, -3, -2, -1, 0])
    g.curve(lambda t: -G * t, 0, PHONE_T)
    g.point(PHONE_T, -PHONE_V, r=2.2)
    p, q = g(T0, -G * T0), g(T1, -G * T0)
    r = g(T1, -G * T1)
    b.path([p, q, r], color="ink", width=style.CONSTR)
    b.label(q, r"\text{slope} = -g", pos="above right", gap=3)
