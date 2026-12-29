"""R1, Chapter 11, fig:emr-densities. The charge on each length of a wire in the frame of a moving charge.

The wire has the ions at rest with the charge lambda on each length and the electrons drifting at v against the
current, with the charge -lambda. In the frame S' of a charge that moves at u along the wire (u > 0 with the
current), the ions carry gamma_u lambda and the electrons -gamma_u (1 + u v / c^2) lambda, eq:emr-wire-charge. The
drift speed is set to v = 0.2c so that the difference shows. The curves run over u from -0.9c to 0.9c: the ions
(upper), the electrons (lower) and their sum -gamma_u u v / c^2 (accent), which is +0.41 at -0.9c, 0 at 0 and
-0.41 at 0.9c.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

V = 0.2


def gam(u: float) -> float:
    return 1 / math.sqrt(1 - u * u)


def ions(u: float) -> float:
    return gam(u)


def electrons(u: float) -> float:
    return -gam(u) * (1 + u * V)


def net(u: float) -> float:
    return ions(u) + electrons(u)


# the sum is exact: the electrons move at w = -(v + u)/(1 + uv) in S', and gamma_w = gamma_u gamma_v (1 + uv)
for u in (-0.9, -0.3, 0.5, 0.9):
    w = -(V + u) / (1 + u * V)
    assert abs(-gam(w) / gam(V) - electrons(u)) < 1e-12
assert abs(net(0.9) + 0.41) < 0.005 and abs(net(-0.9) - 0.41) < 0.005 and net(0.0) == 0.0

ALT = ("A graph of the charge on each length of the wire, in units of lambda, against the speed u of the charge "
       "divided by c, from -0.9 to 0.9 across and from -3 to 3 up. The upper curve, for the ions, is 1 at the "
       "middle and rises to 2.3 at both ends. The lower curve, for the electrons, is -1 at the middle and falls "
       "to -2.7 at the right end and to -1.9 at the left end. The accent curve, their sum, passes through 0 at "
       "the middle, rises to 0.4 at the left end and falls to -0.4 at the right end.")


@figure("r1-11-densities", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def densities(c):
    f = ph.Frame(c, (-0.9, 0.9), (-3, 3), box=(0, 0, 3.2, 2.0))
    f.axes("u/c", r"\lambda'/\lambda", xticks=[-0.9, -0.6, -0.3, 0, 0.3, 0.6, 0.9], yticks=[-3, -2, -1, 0, 1, 2, 3],
           grid=False, yat=-0.9)
    c.path([f(-0.9, 0.0), f(0.9, 0.0)], color="ink", width=style.GRID, dash="dotted")
    n = 240
    us = [-0.9 + 1.8 * i / n for i in range(n + 1)]
    f.curve((us, [ions(u) for u in us]), color="ink", width=style.VECTOR)
    f.curve((us, [electrons(u) for u in us]), color="ink", width=style.VECTOR)
    f.curve((us, [net(u) for u in us]), color="accent", width=style.CURVE)
    c.text(f(0.0, ions(0.0)), "ions", pos="above", gap=4)
    c.text(f(0.0, electrons(0.0)), "electrons", pos="below", gap=4)
    c.text(f(0.45, net(0.45)), "sum", pos="below left", gap=3, color="accent")
