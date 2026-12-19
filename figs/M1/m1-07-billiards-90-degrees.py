"""M1, Chapter 7, fig:billiards-90-degrees. der:equal-masses-right-angle: two smooth balls of the same mass, ball 2 at
rest, an elastic collision. The angles are chosen for the drawing: ball 1 leaves at theta_1 = 35 degrees and ball 2 at
theta_2 = 55 degrees on the other side (ball 2 leaves along the line of the centres, so b/d = sin 55 = 0.82). The
right triangle of eq:equal-masses-2d gives v_1f = v cos 35 = 0.82 v and v_2f = v cos 55 = 0.57 v."""

import math

from _m1_07 import ball

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TH1, TH2 = 35.0, 55.0
V = 1.0
U1 = (math.cos(math.radians(TH1)), math.sin(math.radians(TH1)))
U2 = (math.cos(math.radians(TH2)), -math.sin(math.radians(TH2)))   # also the line of the centres, from 1 to 2
V1F = V * math.cos(math.radians(TH1))
V2F = V * math.cos(math.radians(TH2))
assert abs(V1F * U1[0] + V2F * U2[0] - V) < 1e-12 and abs(V1F * U1[1] + V2F * U2[1]) < 1e-12   # momentum
assert abs(V1F ** 2 + V2F ** 2 - V ** 2) < 1e-12                                            # kinetic energy
assert abs(U1[0] * U2[0] + U1[1] * U2[1]) < 1e-12                                           # a right angle
assert abs(V1F - 0.819) < 0.001 and abs(V2F - 0.574) < 0.001

ALT = ("Two panels. (a) Ball 1 moves to the right with the velocity v 1i and hits ball 2 of the same mass, at rest, "
       "above its centre. After the collision ball 1 moves at 35 degrees above the first path with v 1f, and ball 2 "
       "moves at 55 degrees below it with v 2f. The two paths meet at a right angle, which is marked. (b) The arrows "
       "v 1f and v 2f, tip to tail, add up to v 1i. They meet at a right angle on a circle that has v 1i as its "
       "diameter.")

K = 1.7      # drawing units for the speed v
R = 0.25     # the radius of a ball in the drawing
LI, L1, L2 = r"\mathbf{v}_{1\mathrm{i}}", r"\mathbf{v}_{1\mathrm{f}}", r"\mathbf{v}_{2\mathrm{f}}"


def add(p, v, k=1.0):
    return (p[0] + k * v[0], p[1] + k * v[1])


@figure("m1-07-billiards-90-degrees", size=(FULL, 2.4), panels=2, ratios=(1.35, 1), alt=ALT)
def billiards(a, b):
    c2 = (0.0, 0.0)
    c1 = add(c2, U2, -2 * R)
    # (a) the paths in the plane
    x0 = c1[0] - R - 0.3 - K * V
    a.segment((x0, c1[1]), c1, color="muted", width=style.CONSTR, dash="dashed")
    a.arrow((x0, c1[1]), (x0 + K * V, c1[1]), color="accent", width=style.CURVE, label=LI, pos="above")
    s1, s2 = add(c1, U1, R + 0.08), add(c2, U2, R + 0.08)
    a.segment(c1, s1, color="muted", width=style.CONSTR, dash="dashed")
    a.segment(c1, s2, color="muted", width=style.CONSTR, dash="dashed")
    ball(a, c2, R)
    ball(a, c1, R, fill=tint("accent", 0.75))
    a.label(add(c1, (-0.6, 0.8), R), "1", pos="above left", gap=1)
    a.label(add(c2, (-0.6, -0.8), R), "2", pos="below left", gap=1)
    a.arrow(s1, add(s1, U1, K * V1F), color="accent", width=style.CURVE, label=L1, pos="above left")
    a.arrow(s2, add(s2, U2, K * V2F), color="accent", width=style.CURVE, label=L2, pos="below left")
    a.right_angle(c1, add(c1, U1), add(c1, U2), s=7)
    # (b) the velocities tip to tail, on the circle with v_1i as its diameter
    o = (0.0, 0.0)
    q = add(o, U1, K * V1F)
    b.circle((K * V / 2, 0.0), K * V / 2, color="muted", width=style.CONSTR)
    tot = ph.tip_to_tail(b, o, [add(o, U1, K * V1F), add(o, U2, K * V2F)])
    assert abs(tot[0] - K * V) < 1e-12 and abs(tot[1]) < 1e-12
    ctr, rad = (K * V / 2, 0.0), K * V / 2
    for p0, p1, lab in ((o, q, L1), (q, (K * V, 0.0), L2)):      # each label outside the circle, off its chord
        m = ((p0[0] + p1[0]) / 2 - ctr[0], (p0[1] + p1[1]) / 2 - ctr[1])
        ang = math.degrees(math.atan2(m[1], m[0]))
        b.label(add(ctr, m, rad / math.hypot(*m)), lab, pos=ang, gap=2.5)
    b.label((K * V / 2, 0.0), LI, pos="below", color="accent", gap=2.5)
    assert abs(math.hypot(q[0] - K * V / 2, q[1]) - K * V / 2) < 1e-12      # the vertex lies on the circle
    b.right_angle(q, o, (K * V, 0.0), s=6)
    b.angle(o, (1, 0), q, r"\theta_1", r=18)
    b.angle((K * V, 0.0), q, o, r"\theta_2", r=14)
