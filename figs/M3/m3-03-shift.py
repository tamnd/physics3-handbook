"""M3, Chapter 3, fig:act-shift. The actions of the trial paths z_a of the throw of @ex:act-throw against a, with the
Lagrangian of the thrower, S(a) (upper), and of the cyclist of @ex:act-cyclist, S(a) - (1/2) m v_x^2 T (lower). The
two differ by 1.20 J s for every a, and both are lowest at a = 1."""

import _m3_03 as k
import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(k.action(2) - k.action(0)) < 1e-12
ALT = ("A graph of the action in joule seconds, from minus 0.8 to 1.4, against a from 0 to 2. Two parabolas of the "
       "same shape open upward, one above the other. Both have their lowest point at a equals 1, marked with dots. "
       "A double arrow at a equals 1.75 shows the same gap between them as anywhere else. The upper is marked "
       "thrower, the lower cyclist.")


@figure("m3-03-shift", size=(0.6 * FULL, 2.4), alt=ALT)
def shift(c):
    f = ph.Frame(c, (0, 2), (-0.8, 1.4), box=(0, 0, 3.0, 2.0))
    f.axes("a", "S", yunit=r"J\,s", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-0.5, 0, 0.5, 1], xat=-0.8)
    c.segment(f(0, 0), f(2, 0), color="ink", width=style.CTRL)
    f.curve(k.action, 0, 2, color="series1", width=style.VECTOR)
    f.curve(kb.action_cyclist, 0, 2, color="series2", width=style.VECTOR, dash="dashed")
    for fn, col in ((k.action, "series1"), (kb.action_cyclist, "series2")):
        f.point(1, fn(1), color=col, r=2.0)
    c.arrow(f(1.75, kb.action_cyclist(1.75)), f(1.75, k.action(1.75)), color="muted", width=style.CTRL, both=True)
    c.text(f(0.25, k.action(0.25)), "thrower", pos="above right", gap=3, color="series1")
    c.text(f(0.25, kb.action_cyclist(0.25)), "cyclist", pos="above right", gap=3, color="series2")
