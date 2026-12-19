"""M1, Chapter 7, fig:two-d-momentum-triangle. eq:momentum-2d as a drawing, for body 1 that hits body 2 at rest off
centre. The numbers are a model chosen for the drawing, not data: two smooth discs of the same mass and radius R, the
impact parameter b = R, so that the line of the centres makes 30 degrees with the first path (eq:contact-angle), and
the coefficient of restitution e = 0.5, so that the collision is not elastic. Body 2 leaves along the line of the
centres with p_2f = (1 + e)/2 p_1i cos 30; then p_1f = p_1i - p_2f. With p_1i = 3.0 (any unit): p_1f = 1.63 at
36.6 degrees on one side of the first path, p_2f = 1.95 at 30.0 degrees on the other side."""

import math

from _m1_07 import ball

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

E = 0.5
ALPHA = math.radians(30)
P1I = (3.0, 0.0)
N = (math.cos(ALPHA), -math.sin(ALPHA))  # the line of the centres, from body 1 to body 2
S = 0.5 * (1 + E) * P1I[0] * math.cos(ALPHA)
P2F = (S * N[0], S * N[1])
P1F = (P1I[0] - P2F[0], P1I[1] - P2F[1])
TH1 = math.degrees(math.atan2(P1F[1], P1F[0]))
TH2 = -math.degrees(math.atan2(P2F[1], P2F[0]))
assert abs(P1F[0] + P2F[0] - P1I[0]) < 1e-12 and abs(P1F[1] + P2F[1] - P1I[1]) < 1e-12   # p_1i = p_1f + p_2f
assert abs(TH2 - 30.0) < 1e-9 and abs(TH1 - 36.6) < 0.05
assert abs(math.hypot(*P1F) - 1.63) < 0.005 and abs(math.hypot(*P2F) - 1.95) < 0.005
assert math.hypot(*P1F) ** 2 + math.hypot(*P2F) ** 2 < P1I[0] ** 2       # equal masses: less kinetic energy after

ALT = ("Two panels. (a) Ball 1 moves to the right with the momentum p 1i and hits ball 2, which is at rest, above its "
       "centre. After the collision ball 1 moves up and to the right with the momentum p 1f, at the angle theta 1 of "
       "36.6 degrees to the first path. Ball 2 moves down and to the right with the momentum p 2f, at the angle theta "
       "2 of 30 degrees. (b) Placed tip to tail, the arrows p 1f and p 2f go from the tail of p 1i to its tip. The "
       "three arrows make a triangle.")

K = 0.55     # drawing units for one unit of momentum
R = 0.3      # the radius of a ball in the drawing
LI, L1, L2 = r"\mathbf{p}_{1\mathrm{i}}", r"\mathbf{p}_{1\mathrm{f}}", r"\mathbf{p}_{2\mathrm{f}}"


def unit(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n)


def add(p, v, k=1.0):
    return (p[0] + k * v[0], p[1] + k * v[1])


@figure("m1-07-two-d-momentum-triangle", size=(FULL, 2.0), panels=2, ratios=(2.3, 1), alt=ALT)
def triangle(a, b):
    c2 = (0.0, 0.0)
    c1 = add(c2, N, -2 * R)
    u1, u2 = unit(P1F), unit(P2F)
    # (a) the collision in the plane
    x0 = c1[0] - R - 0.35 - K * P1I[0]
    a.segment((x0, c1[1]), (c1[0], c1[1]), color="muted", width=style.CONSTR, dash="dashed")
    a.arrow((x0, c1[1]), (x0 + K * P1I[0], c1[1]), color="accent", width=style.CURVE, label=LI, pos="above")
    for p in (c1, c2):
        a.segment(p, (p[0] + 1.25, p[1]), color="muted", width=style.CONSTR, dash="dashed")
    ball(a, c2, R, label="2")
    ball(a, c1, R, label="1", fill=tint("accent", 0.75))
    s1, s2 = add(c1, u1, R + 0.06), add(c2, u2, R + 0.06)
    a.arrow(s1, add(s1, P1F, K), color="accent", width=style.CURVE, label=L1, pos="above left")
    a.arrow(s2, add(s2, P2F, K), color="accent", width=style.CURVE, label=L2, pos="below left")
    a.angle(c1, add(c1, (1, 0)), add(c1, u1), r"\theta_1", r=34)
    a.angle(c2, add(c2, u2), add(c2, (1, 0)), r"\theta_2", r=34)
    # (b) the momenta after, tip to tail, add up to the momentum before
    o = (0.0, 0.0)
    tot = ph.tip_to_tail(b, o, [(K * P1F[0], K * P1F[1]), (K * P2F[0], K * P2F[1])], [L1, L2], total=LI)
    assert abs(tot[0] - K * P1I[0]) < 1e-12 and abs(tot[1]) < 1e-12
    v = (K * P1I[0], 0.0)
    b.angle(o, (1, 0), u1, r"\theta_1", r=16)
    b.angle(v, add(v, P2F, -1), o, r"\theta_2", r=16)
