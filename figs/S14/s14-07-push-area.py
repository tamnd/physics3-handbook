"""S14, Chapter 7, fig:snd-push-area. The push of ex:snd-push-area (SKATE_* of _s14_07b, made-up values): 0 to 150 N
in 0.40 s, 150 N for 0.60 s, back to 0 in 0.40 s, on a skateboarder and board of 50 kg. (a) The force-time graph, a
trapezoid. (b) The acceleration-time graph (0 to 3.0 m/s^2), with its area in three shaded parts marked 0.60, 1.8
and 0.60 m/s. Both against the time, 0 to 1.6 s.
"""

from _s14_07b import SKATE_A, SKATE_DOWN, SKATE_F, SKATE_HOLD, SKATE_UP, skate_force

from phb.figlib import figure
from phb.figlib import physics as ph

T1, T2, T3 = SKATE_UP, SKATE_UP + SKATE_HOLD, SKATE_UP + SKATE_HOLD + SKATE_DOWN
assert (SKATE_F, SKATE_A, round(T3, 2)) == (150.0, 3.0, 1.4)

ALT = ("Two graphs side by side against the time t from 0 to 1.6 s. (a) The force F in newtons rises in a straight "
       "line from 0 to 150 at 0.4 s, stays at 150 until 1.0 s and falls in a straight line to 0 at 1.4 s. (b) The "
       "acceleration a in metres per second squared has the same shape, with a top of 3. The area under it is "
       "shaded in three parts: two triangles, each marked 0.60, and a rectangle between them marked 1.8 m/s.")


@figure("s14-07-push-area", size=(5.3, 1.8), alt=ALT)
def push_area(c):
    ts = [0.0, T1, T2, T3, 1.6]
    f = ph.Frame(c, (0, 1.6), (0, 200), box=(0.0, 0.0, 1.9, 1.2))
    f.axes("t", "F", "s", "N", xticks=[0, 0.4, 0.8, 1.2, 1.6], yticks=[0, 50, 100, 150, 200], over=(0.08, 0.06))
    f.curve((ts, [skate_force(t) for t in ts]), color="ink")
    c.text((-0.45, 1.45), "(a)")

    g = ph.Frame(c, (0, 1.6), (0, 4), box=(2.85, 0.0, 4.75, 1.2))
    g.axes("t", "a", "s", "m/s^2", xticks=[0, 0.4, 0.8, 1.2, 1.6], yticks=[0, 1, 2, 3, 4], over=(0.08, 0.06))
    c.region([g(0, 0), g(T1, SKATE_A), g(T1, 0)], color="accent", k=0.8)
    c.region([g(T1, 0), g(T1, SKATE_A), g(T2, SKATE_A), g(T2, 0)], color="accent", k=0.65)
    c.region([g(T2, 0), g(T2, SKATE_A), g(T3, 0)], color="accent", k=0.8)
    g.curve((ts, [skate_force(t) / 50.0 for t in ts]), color="accent")
    c.label(g(0.27, 1.0), r"0.60", pos="center")
    c.label(g((T1 + T2) / 2, 1.5), r"1.8\,\mathrm{m/s}", pos="center")
    c.label(g(T2 + 0.13, 1.0), r"0.60", pos="center")
    c.text((2.4, 1.45), "(b)")
