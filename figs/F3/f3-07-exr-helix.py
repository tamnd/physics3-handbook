"""F3, Chapter 7, fig:lsi-exr-helix. The spiral ramp of exr:lsi-helix.

A ramp that winds 4 times round a vertical axis at the radius r = 3.0 m and rises 16 m. A person of 60 kg walks up it.
The work of gravity is -m g h = -9417.6 J (with g = 9.81 m/s^2), the length of the ramp is 77.08 m, and a rolling force
of 15 N along it does -1156 J (all asserted). The drawing is a view from a little above: the point at the angle a and
the height z is drawn at (r sin a, 0.3 z - 0.3 r cos a), and the parts at the back are dashed.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style

R, TURNS, H, M, G, F_ROLL = 3.0, 4, 16.0, 60.0, 9.81, 15.0
LENGTH = math.hypot(2 * math.pi * R * TURNS, H)
assert round(-M * G * H, 1) == -9417.6 and round(LENGTH, 2) == 77.08 and round(-F_ROLL * LENGTH) == -1156
K = 0.3

ALT = ("A spiral ramp that winds four times round a dashed vertical axis, like a spring, seen from a little above. "
       "Its radius r is 3.0 metres and it rises 16 metres from the bottom to the top. A dot marks the start at the "
       "bottom and an arrow shows the way up. The parts of the ramp at the back are dashed.")


def P(a, z):
    return np.array([R * math.sin(a), K * z - K * R * math.cos(a)])


@figure("f3-07-exr-helix", size=(HALF, 2.4), alt=ALT)
def exr_helix(c):
    c.view(-4.2, 5.6, -1.6, K * H + 1.6)
    c.path([(0, -1.2), (0, K * H + 1.2)], color="ink", width=style.AXIS, dash="dashed")
    n = 60
    for k in range(4 * TURNS):
        a0 = k * math.pi / 2
        ts = np.linspace(a0, a0 + math.pi / 2, n)
        pts = [P(a, H * a / (2 * math.pi * TURNS)) for a in ts]
        back = math.cos(a0 + math.pi / 4) < 0
        c.path(pts, color="accent", width=style.CURVE if not back else style.CONSTR,
               dash="dashed" if back else "solid")
    a = 2 * math.pi * 1.25
    p, q = P(a - 0.15, H * (a - 0.15) / (2 * math.pi * TURNS)), P(a + 0.15, H * (a + 0.15) / (2 * math.pi * TURNS))
    c.path([p, q], color="accent", width=style.CURVE, arrow="->")
    zq = H / (4 * TURNS)
    c.path([(0, K * zq), P(math.pi / 2, zq)], color="muted", width=style.CONSTR)
    c.label((1.2, K * zq), r"r", pos="below", gap=2)
    c.path([(4.4, -K * R), (4.4, K * H - K * R)], color="muted", width=style.CONSTR)
    c.label((4.4, K * H / 2 - K * R), r"16\,\mathrm{m}", pos="right", gap=2)
    c.point(P(0, 0), color="ink")
