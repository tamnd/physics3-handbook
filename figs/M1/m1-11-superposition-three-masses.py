"""M1, Chapter 11, fig:superposition-three-masses. Three point masses m, 2m and 3m pull a test mass at P. Each pull
is G m_i m_P / d_i^2 toward its mass; the net force is their vector sum, drawn tip to tail. The positions are in units
of a length L, and the forces in units of G m m_P / L^2."""

import math

from _m1_11 import ball

from phb.figlib import WIDE, figure, style

P = (0.0, 0.0)
MASSES = [(1, (-1.6, 1.2)), (2, (2.0, 1.0)), (3, (1.0, -1.7))]


def pull(m, q):
    dx, dy = q[0] - P[0], q[1] - P[1]
    d = math.hypot(dx, dy)
    return (m * dx / d ** 3, m * dy / d ** 3)


PULLS = [pull(m, q) for m, q in MASSES]
NET = (sum(f[0] for f in PULLS), sum(f[1] for f in PULLS))
K = 1.9    # drawing units per unit of force
assert abs(math.hypot(*NET) - 0.643) < 0.001, math.hypot(*NET)

ALT = ("Left: three balls of mass m, 2m and 3m around a test mass at the point P. From P three arrows point toward "
       "the three balls; the longest points toward 3m, the nearest and heaviest. Right: the same three arrows put tip "
       "to tail, and the net force from the start of the first to the tip of the last.")


@figure("m1-11-superposition-three-masses", size=(WIDE, 2.3), alt=ALT)
def superpose(c):
    for (m, q), lab in zip(MASSES, ("m", "2m", "3m")):
        rad = 0.12 + 0.05 * m
        ball(c, q, rad, color="muted", k=0.5)
        c.label((q[0] + 0.7 * rad, q[1] + 0.7 * rad), lab, pos="above right", gap=2)
        c.helper(P, q)
    ball(c, P, 0.08, color="accent", k=0.3)
    c.label(P, "P", pos="below left", gap=6)
    for (m, q), f, i in zip(MASSES, PULLS, (1, 2, 3)):
        c.arrow(P, (K * f[0], K * f[1]), color="ink", width=style.CURVE, label=rf"\mathbf{{F}}_{i}", pos="auto", at=0.75)
    # tip to tail on the right
    O = (4.0, -0.6)
    x, y = O
    for f, i in zip(PULLS, (1, 2, 3)):
        q = (x + K * f[0], y + K * f[1])
        c.arrow((x, y), q, color="ink", width=style.VECTOR, label=rf"\mathbf{{F}}_{i}", pos="auto", at=0.5)
        x, y = q
    c.arrow(O, (x, y), color="accent", width=style.CURVE, label=r"\mathbf{F}_\text{net}", pos="auto", at=0.55)
