"""M2, Chapter 1, fig:sho-exr-phase, for exr:sho-phase-read. One motion in the phase plane, to read.

The ellipse has the semi-axes A = 3.0 cm along x and A omega0 = 12 cm/s along the velocity, so omega0 = 4.0 rad/s.
The dot is the state at t = 0: x0 = -1.5 cm and v0 = -sqrt(3)/2 x 12 = -10.4 cm/s, on the ellipse (assert). The state
moves clockwise.
"""

import math

from _m2_01 import X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, W0 = 3.0, 4.0
X0 = -1.5
V0 = -math.sqrt(3) / 2 * A * W0
assert abs((X0 / A) ** 2 + (V0 / (A * W0)) ** 2 - 1) < 1e-12

ALT = ("A graph of the velocity in centimetres per second against the position in centimetres, with a grid. An "
       "ellipse round the origin reaches 3 centimetres on the position axis and 12 centimetres per second on the "
       "velocity axis. Arrows on it point clockwise. A dot on the ellipse at minus 1.5 centimetres, below the axis, "
       "marks the start.")


@figure("m2-01-exr-phase", size=(FULL * 0.75, 2.8), alt=ALT)
def phase(c):
    f = ph.Frame(c, (-4, 4), (-16, 16), box=(0, 0, 3.8, 3.2))
    f.axes("x", "\\dot{x}", "cm", "cm/s", xticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4],
           yticks=[-16, -12, -8, -4, 0, 4, 8, 12, 16])
    th = [2 * math.pi * k / 240 for k in range(241)]
    f.curve(([A * math.cos(t) for t in th], [-A * W0 * math.sin(t) for t in th]), color=X)
    for t0 in (0.3 * math.pi, 1.3 * math.pi):
        p = f(A * math.cos(t0), -A * W0 * math.sin(t0))
        q = f(A * math.cos(t0 + 0.06), -A * W0 * math.sin(t0 + 0.06))
        c.path([p, q], color=X, width=style.VECTOR, arrow="->")
    f.point(X0, V0, r=2.2)
