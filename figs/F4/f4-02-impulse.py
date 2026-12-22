"""F4, Chapter 2, fig:ctr-impulse. The answer of an oscillator to a kick, by closing the path.

(a) and (b): the plane of a complex omega in units of omega_0, drawn for gamma = 0.3 omega_0 so that the poles at
+-omega_d + i gamma = +-0.953939 + 0.3 i (dots, asserted) stand clear of the axis. The path (accent, with arrows) is
the real axis from -2 to 2 closed by a half circle of radius 2: (a) for t < 0 below, clockwise, enclosing no pole;
(b) for t > 0 above, counterclockwise, round both poles. (c) The body of ex:ctr-kick, m = 0.50 kg, k = 12.5 N/m,
gamma = 0.40 1/s and J = 0.10 N s: x(t) = (J/m omega_d) e^(-gamma t) sin(omega_d t) for t > 0 and 0 before (accent),
in cm against t from -1 s to 6 s, between the envelopes +-(J/m omega_d) e^(-gamma t) = +-4.01286 e^(-0.4 t) cm
(dashed). The dot marks the first maximum, x = 3.549 cm at t = 0.299 s (asserted).
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GS = 0.3
WDS = math.sqrt(1 - GS * GS)
POLES = [WDS + 1j * GS, -WDS + 1j * GS]
for p in POLES:
    assert abs(1 - p * p + 2j * GS * p) < 1e-12
assert round(WDS, 6) == 0.953939
R = 2.0

M, K, GAM, J = 0.50, 12.5, 0.40, 0.10
W0 = math.sqrt(K / M)
WD = math.sqrt(W0 * W0 - GAM * GAM)
A = 100 * J / (M * WD)                  # cm
T1 = math.atan(WD / GAM) / WD
X1 = A * math.exp(-GAM * T1) * math.sin(WD * T1)
assert round(A, 5) == 4.01286 and round(T1, 3) == 0.299 and round(X1, 3) == 3.549
T = np.linspace(0.0, 6.0, 3001)
X = A * np.exp(-GAM * T) * np.sin(WD * T)
assert abs(X.max() - X1) < 1e-4

ALT = ("(a) The plane of a complex frequency with two dots a little above the real axis, near minus 1 and plus 1. "
       "A coloured path runs along the real axis from minus 2 to 2 and returns by a half circle below the axis, "
       "clockwise; the dots stay outside it. (b) The same plane, with the half circle above the axis, "
       "counterclockwise, so that the path encloses both dots. (c) A graph of the position in centimetres against "
       "the time from minus 1 to 6 seconds. It is zero until the time 0, then swings up to a dot at about 3.5 "
       "centimetres at 0.3 seconds and oscillates with a shrinking amplitude between two dashed curves that fall "
       "from plus and minus 4 toward zero.")


def plane(c, below):
    c.view(-2.55, 2.75, -2.3, 2.35)
    zaxes(c, -2.35, 2.35, -2.25, 2.25, xticks=[], yticks=[], names=("", ""))
    arc = circle_pts(0, R, 0.0, -math.pi if below else math.pi, 200)
    loop = np.concatenate([np.linspace(-R, R, 120), arc[1:]])
    c.path(xy(loop), color="accent", width=style.CURVE)
    along(c, xy(loop), 0.25, color="accent", width=style.CURVE)
    along(c, xy(loop), 0.75, color="accent", width=style.CURVE)
    for p in POLES:
        c.point((p.real, p.imag), r=2.0)
    c.label((-R, 0.0), "-R", pos="above left" if below else "below left", gap=2)
    c.label((R, 0.0), "R", pos="above right" if below else "below right", gap=2)


@figure("f4-02-impulse", size=(FULL, 1.9), panels=3, ratios=(0.85, 0.85, 1.3), share=False, alt=ALT)
def impulse(a, b, c):
    plane(a, True)
    a.caption = "$t < 0$"
    plane(b, False)
    b.caption = "$t > 0$"

    f = ph.Frame(c, (-1, 6), (-4.5, 4.5), box=(0, 0, 2.6, 1.8))
    f.axes("t", "x", "s", "cm", xticks=[0, 2, 4, 6], yticks=[-4, 0, 4], grid=False, xat=-4.5)
    c.path([f(-1, 0), f(6, 0)], color="light", width=style.GRID)
    for s in (1, -1):
        f.curve((T, s * A * np.exp(-GAM * T)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((np.concatenate([[-1.0, 0.0], T]), np.concatenate([[0.0, 0.0], X])), color="accent", width=style.CURVE)
    f.point(T1, X1, r=1.8)
    c.caption = "the kicked body"
