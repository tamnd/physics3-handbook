"""M2, Chapter 1, fig:sho-start-data. The motion of ex:sho-pull-push.

m = 0.50 kg, k = 20 N/m, x0 = 3.0 cm, v0 = 0.20 m/s: omega0 = 6.32 rad/s, A = 4.36 cm, phi = 0.812 rad, and the
first crest at t = phi/omega0 = 0.128 s (asserts). The short line through the start has the slope v0 = 20 cm/s.
The dashed curve is x0 cos(omega0 t), the same start with no push.
"""

import math

from _m2_01 import DASH, X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K, X0, V0 = 0.50, 20.0, 3.0, 20.0          # kg, N/m, cm, cm/s
W0 = math.sqrt(K / M)
A = math.hypot(X0, V0 / W0)
PHI = math.atan2(V0 / W0, X0)
TC = PHI / W0
assert abs(W0 - 6.32) < 0.005 and abs(A - 4.36) < 0.005 and abs(PHI - 0.812) < 0.0005 and abs(TC - 0.128) < 0.0005

ALT = ("A graph of the position in centimetres against time from 0 to 1.2 seconds. A dot at 3 centimetres at t = 0 "
       "marks the start, with a short straight line through it that slopes up. The solid curve rises from the dot to "
       "a crest of 4.36 centimetres at 0.128 seconds, then swings between plus and minus 4.36. A dashed curve starts "
       "at the same dot at its crest, swings between plus and minus 3, and runs ahead of the solid curve.")


@figure("m2-01-start-data", size=(FULL, 2.4), alt=ALT)
def start(c):
    f = ph.Frame(c, (0, 1.2), (-5.5, 6.2), box=(0, 0, 6.6, 3.2))
    f.axes("t", "x", "s", "cm", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[-4, -2, 0, 2, 4], xat=0)
    f.curve(lambda t: X0 * math.cos(W0 * t), 0, 1.2, color="muted", width=style.VECTOR, dash="dashed")
    f.curve(lambda t: A * math.cos(W0 * t - PHI), 0, 1.2, color=X)
    c.segment(f(-0.03, X0 - 0.03 * V0), f(0.075, X0 + 0.075 * V0), color="ink", width=style.VECTOR)
    f.point(0, X0, r=2.0)
    c.label(f(0.075, X0 + 0.075 * V0), "v_0", pos="above left", gap=2)
    c.segment(f(TC, 0), f(TC, A), color="muted", width=style.CONSTR, dash="dashed")
    c.segment(f(TC, A), f(0.5, A), color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(0.5, A), "A = 4.36\\,\\mathrm{cm}", pos="right", gap=2)
    c.label(f(TC, A), "t = 0.128\\,\\mathrm{s}", pos="above right", gap=3)
    c.label(f(0, X0), "x_0", pos="left", gap=4)
