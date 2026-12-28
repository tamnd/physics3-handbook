"""M3, Chapter 3, fig:act-exr-two-step. The throw of @ex:act-grid-throw on a grid of two steps of 0.5 s
(exr:act-two-steps). (a) The grid path through (0, 0), (0.5 s, q_1) and (1 s, 0) for the stationary q_1 = g Dt^2/2
(ink), with the smooth parabola (dashed). (b) The discrete action S_d = m q_1^2/Dt - m g Dt q_1 against q_1, lowest
at that q_1."""

import _m3_03 as k
import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT = 0.5
Q1 = 0.5 * k.G * DT ** 2


def s_two(q1):
    return kb.s_grid([0.0, q1, 0.0], dt=DT)


assert abs(s_two(Q1) - (k.M * Q1 ** 2 / DT - k.M * k.G * DT * Q1)) < 1e-12
assert s_two(Q1) < s_two(Q1 + 0.01) and s_two(Q1) < s_two(Q1 - 0.01)
ALT = ("Two panels. (a) A graph of the height in metres, from 0 to 1.5, against the time from 0 to 1 second. A "
       "black roof shape of two straight segments goes from 0 up to a point q 1 at half a second and down to 0. "
       "A dashed parabola touches its top. (b) A graph of the discrete action in joule seconds against q 1 in "
       "metres, from 0 to 2.5: a parabola that opens upward, with its lowest point marked.")


@figure("m3-03-exr-two-step", size=(FULL, 2.4), panels=2, alt=ALT)
def two_step(a, b):
    f = ph.Frame(a, (0, 1), (0, 1.5), box=(0, 0, 3.0, 2.0))
    f.axes("t", "q", xunit="s", yunit="m", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1, 1.5])
    f.curve(k.z_true, 0, 1, color="muted", width=style.CTRL, dash="dashed")
    a.path([f(0, 0), f(DT, Q1), f(1, 0)], color="ink", width=style.VECTOR)
    for t, q in ((0, 0), (DT, Q1), (1, 0)):
        f.point(t, q, color="ink", r=2.0)
    a.label(f(DT, Q1), r"q_1", pos="above right", gap=2)
    a.caption = "two steps"
    g = ph.Frame(b, (0, 2.5), (-0.6, 0.2), box=(0, 0, 3.0, 2.0))
    g.axes(r"q_1", r"S_\mathrm{d}", xunit="m", yunit=r"J\,s", xticks=[0, 1, 2], yticks=[-0.6, -0.4, -0.2, 0, 0.2],
           xat=-0.6)
    b.segment(g(0, 0), g(2.5, 0), color="ink", width=style.CTRL)
    g.curve(s_two, 0, 2.5, color="accent", width=style.VECTOR)
    g.point(Q1, s_two(Q1), color="ink", r=2.0)
    b.caption = "its action"
