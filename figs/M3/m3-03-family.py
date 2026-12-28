"""M3, Chapter 3, fig:act-family. The trial paths of @ex:act-throw, z_a(t) = a (g/2) t (T - t) with x = v_x t, for
a = 0, 0.5, 1, 1.5 and 2 (a), and their action from @eq:act-throw against a (b): S(a) = 1.20 + 0.601 (a^2 - 2a) J s,
a parabola with its lowest point, 0.599 J s, at the true path a = 1."""

import numpy as np

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AS = (0.0, 0.5, 1.0, 1.5, 2.0)
assert [round(k.action(a), 3) for a in AS] == [1.2, 0.749, 0.599, 0.749, 1.2]
ALT = ("Two panels. (a) A graph of the height in metres, from 0 to 2.5, against the distance across from 0 to 4 "
       "metres. Five arcs join the two ends: a straight line along the bottom, marked a equals 0, and arcs that rise "
       "0.6, 1.2, 1.8 and 2.5 metres, marked a equals 0.5, 1, 1.5 and 2. The arc a equals 1 is black. (b) A graph "
       "of the action S in joule seconds, from 0.4 to 1.4, against a from 0 to 2. A parabola opens upward with its "
       "lowest point at a equals 1, at 0.6 joule seconds, and dots at the five values of a.")


@figure("m3-03-family", size=(FULL, 2.4), panels=2, alt=ALT)
def family(a, b):
    f = ph.Frame(a, (0, 4), (0, 2.5), box=(0, 0, 3.0, 2.0))
    f.axes("x", "z", xunit="m", yunit="m", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1, 1.5, 2, 2.5])
    for s in AS:
        col, w = ("ink", style.VECTOR) if s == 1.0 else ("muted", style.CTRL)
        f.curve(lambda x, s=s: s * k.z_true(x / k.VX), 0, 4, color=col, width=w)
        a.label(f(2.0, s * k.z_true(0.5)), f"a = {s:g}", pos="above", gap=1.5, size="footnotesize",
                color="ink" if s == 1.0 else "mutedtext")
    a.caption = "the paths"
    g = ph.Frame(b, (0, 2), (0.4, 1.4), box=(0, 0, 3.0, 2.0))
    g.axes("a", "S", yunit=r"J\,s", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0.4, 0.6, 0.8, 1.0, 1.2, 1.4])
    g.curve(k.action, 0, 2, color="accent", width=style.VECTOR)
    for s in AS:
        g.point(s, k.action(s), color="ink", r=2.0)
    b.text(g(1.0, k.action(1.0)), "true path", pos="below", gap=4)
    b.caption = "the action of each path"
