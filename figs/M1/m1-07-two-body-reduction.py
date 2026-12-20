"""M1, Chapter 7, fig:two-body-reduction. (a) Two bodies, m1 = 2 m2, on orbits about their centre of mass; the orbit of
body 1 is the relative orbit scaled by m2/M = 1/3, the orbit of body 2 by m1/M = 2/3, on the other side. (b) One body
of mass mu on the relative orbit r(theta) = p/(1 + 0.4 cos theta) about a fixed centre."""

import math

from phb.figlib import FULL, figure, style, tint

M1, M2 = 2.0, 1.0
M = M1 + M2
MU = M1 * M2 / M
assert abs(MU - 2 / 3) < 1e-12
EC, PP = 0.4, 1.1


def rel(t):
    r = PP / (1 + EC * math.cos(t))
    return r * math.cos(t), r * math.sin(t)


ALT = ("(a) Two bodies, a large one m1 and a small one m2, on opposite sides of a cross that marks their centre of "
       "mass. Each moves on an ellipse with a focus at the cross; the ellipse of the small body is twice as large. "
       "Opposite arrows between them are the forces. (b) One body of mass mu on the larger ellipse about a fixed point "
       "at its focus, with the vector r from the fixed point to the body.")

TH = 2.2


def orbit(c, o, k, color, dash="solid"):
    pts = []
    for i in range(241):
        x, y = rel(2 * math.pi * i / 240)
        pts.append((o[0] + k * x, o[1] + k * y))
    c.path(pts, color=color, width=style.VECTOR, dash=dash, closed=True)


def cross(c, p, s=0.08):
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color="ink", width=style.VECTOR)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color="ink", width=style.VECTOR)


@figure("m1-07-two-body-reduction", size=(FULL, 2.4), alt=ALT)
def reduction(c):
    o = (1.6, 0.0)
    orbit(c, o, M2 / M, "series1")
    orbit(c, o, -M1 / M, "series2")
    x, y = rel(TH)
    p1 = (o[0] + M2 / M * x, o[1] + M2 / M * y)
    p2 = (o[0] - M1 / M * x, o[1] - M1 / M * y)
    c.circle(p1, 0.16, color="series1", width=style.VECTOR, fill=tint("series1", 0.6))
    c.circle(p2, 0.1, color="series2", width=style.VECTOR, fill=tint("series2", 0.6))
    c.label(p1, r"m_1", pos="above left", gap=5)
    c.label(p2, r"m_2", pos="below right", gap=4)
    cross(c, o)
    c.label(o, r"\text{CM}", pos="below", gap=6)
    d = ((p2[0] - p1[0]), (p2[1] - p1[1]))
    L = math.hypot(*d)
    u = (d[0] / L, d[1] / L)
    FL = 0.16                                    # the forces are equal and opposite: arrows of one length
    c.arrow((p1[0] + 0.17 * u[0], p1[1] + 0.17 * u[1]), (p1[0] + (0.17 + FL) * u[0], p1[1] + (0.17 + FL) * u[1]),
            color="ink", width=style.VECTOR)
    c.arrow((p2[0] - 0.11 * u[0], p2[1] - 0.11 * u[1]), (p2[0] - (0.11 + FL) * u[0], p2[1] - (0.11 + FL) * u[1]),
            color="ink", width=style.VECTOR)
    c.text((-0.4, 1.3), "(a)", pos="right")
    q = (6.2, 0.0)
    orbit(c, q, 1.0, "ink")
    c.point(q, r=2.4)
    pm = (q[0] + x, q[1] + y)
    c.circle(pm, 0.13, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.arrow(q, (pm[0] - 0.13 * x / math.hypot(x, y), pm[1] - 0.13 * y / math.hypot(x, y)), color="ink",
            width=style.VECTOR, label=r"\mathbf{r}", pos="below left", at=0.55)
    c.label(pm, r"\mu", pos="above left", gap=5)
    c.text((q[0] + 0.2, -0.2), "fixed", pos="below")
    c.text((4.2, 1.3), "(b)", pos="right")
