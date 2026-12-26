"""M3, Chapter 3, fig:act-focus. True paths x = (v_0/omega_0) sin(omega_0 t) of the oscillator of @ex:act-oscillator
(omega_0 = pi rad/s), all leaving x = 0 at t = 0, for v_0 = +-0.15, +-0.30, +-0.45 and +-0.60 m/s, up to 1.5 s. They
meet again at x = 0 at t = 1.0 s, half a period: the kinetic focus. The path with v_0 = 0.45 m/s is in ink."""

import math

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V0S = (-0.6, -0.45, -0.3, -0.15, 0.15, 0.3, 0.45, 0.6)
assert all(abs(v / k.W0 * math.sin(k.W0 * 1.0)) < 1e-15 for v in V0S)
ALT = ("A graph of the place x in metres, from minus 0.2 to 0.2, against the time from 0 to 1.5 seconds. Eight sine "
       "curves of different heights leave the point x equals 0 at time 0, spread out, and all come back together at "
       "x equals 0 at 1 second, where a dashed line is marked kinetic focus. After it they spread out again on the "
       "other side.")


@figure("m3-03-focus", size=(0.8 * FULL, 2.4), alt=ALT)
def focus(c):
    f = ph.Frame(c, (0, 1.5), (-0.2, 0.2), box=(0, 0, 3.0, 2.0))
    f.axes("t", "x", xunit="s", yunit="m", xticks=[0, 0.5, 1, 1.5], yticks=[-0.2, -0.1, 0, 0.1, 0.2])
    c.segment(f(0, 0), f(1.5, 0), color="ink", width=style.CTRL)
    c.segment(f(1, -0.2), f(1, 0.2), color="muted", width=style.CONSTR, dash="dashed")
    for v in V0S:
        col, w = ("ink", style.VECTOR) if v == 0.45 else ("muted", style.CTRL)
        f.curve(lambda t, v=v: v / k.W0 * math.sin(k.W0 * t), 0, 1.5, color=col, width=w)
    f.point(0, 0, color="ink", r=2.0)
    f.point(1, 0, color="accent", r=2.4)
    c.text(f(1, 0.2), "kinetic focus", pos="above", gap=3)
