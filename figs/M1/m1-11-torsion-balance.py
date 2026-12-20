"""M1, Chapter 11, fig:torsion-balance. The torsion balance of Cavendish, not to scale. (a) From the side: a wire from
the top holds the rod with the small balls m; the large balls M hang from a frame that turns about the same axis.
(b) From above: each large ball pulls the near small ball with GMm/r^2; the two forces make a torque that turns the rod
by the angle theta. The dashed circles are the other position of the large balls, which turns the rod the other way."""

import math

from _m1_11 import ball, force

from phb.figlib import FULL, figure, style

ALT = ("(a) A side view of the torsion balance: a thin wire hangs from a support at the top and holds a horizontal "
       "rod with a small ball at each end. Two large balls hang beside the small balls, at the same height, from a frame that can "
       "turn about the axis of the wire. (b) A view from above: the rod, turned by a small angle theta, with a small "
       "ball m at each end. A large ball M sits close to each small ball, on opposite sides, at the distance r. "
       "Arrows show the two pulls, which turn the rod. Dashed circles show the other position of the large balls.")

TH = math.radians(12)          # the angle of the rod in (b), drawn large to be seen
H = 0.9                        # half the length of the rod


@figure("m1-11-torsion-balance", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def balance(a, b):
    # (a) from the side
    a.segment((-0.5, 1.6), (0.5, 1.6), color="ink", width=2.4)
    a.segment((0, 1.6), (0, 0.6), color="ink", width=style.CONSTR)
    a.text((0.04, 1.2), "wire", pos="right", size="small")
    a.segment((-H, 0.6), (H, 0.6), color="ink", width=1.6)
    for s in (-1, 1):
        ball(a, (s * H, 0.6), 0.07, color="muted", k=0.5)
    a.label((H, 0.6), "m", pos="above", size="small", gap=6)
    a.label((-H, 0.6), "m", pos="above", size="small", gap=6)
    a.segment((0, 1.6), (0, 1.75), color="ink", width=style.VECTOR)
    X = H + 0.36                           # the large balls, beside the small ones, from a frame
    for s in (-1, 1):
        a.segment((s * 0.3, 1.6), (s * 0.3, 1.45), color="muted", width=style.VECTOR)   # the frame hangs from the support
        a.segment((s * 0.3, 1.45), (s * X, 1.45), color="muted", width=style.VECTOR)
        a.segment((s * X, 1.45), (s * X, 0.88), color="muted", width=style.VECTOR)
        ball(a, (s * X, 0.6), 0.28, color="accent", k=0.6)
    a.label((X, 0.6), "M", pos="center", size="small")
    # (b) from above
    b.helper((0, 0), (1.3, 0))
    u = (math.cos(TH), math.sin(TH))
    p, q = (H * u[0], H * u[1]), (-H * u[0], -H * u[1])
    b.segment(q, p, color="ink", width=1.6)
    b.point((0, 0), color="ink")
    for s in (p, q):
        ball(b, s, 0.07, color="muted", k=0.5)
    b.label(p, "m", pos="right", size="small", gap=6)
    r = 0.42
    n = (-u[1], u[0])                     # the normal to the rod
    big1 = (p[0] + r * n[0], p[1] + r * n[1])
    big2 = (q[0] - r * n[0], q[1] - r * n[1])
    for B in (big1, big2):
        ball(b, B, 0.25, color="accent", k=0.6)
    b.label(big1, "M", pos="center", size="small")
    for B in ((p[0] - r * n[0], p[1] - r * n[1]), (q[0] + r * n[0], q[1] + r * n[1])):
        ball(b, B, 0.25, color="muted", k=0.95, dash="dashed")
    force(b, p, (0.22 * n[0], 0.22 * n[1]))
    force(b, q, (-0.22 * n[0], -0.22 * n[1]))
    b.label((p[0] + 0.11 * n[0], p[1] + 0.11 * n[1]), "F", pos="left", size="small", color="accent", gap=5)
    b.angle((0, 0), (1, 0), u, r"\theta", r=30)
    b.label(((p[0] + big1[0]) / 2, (p[1] + big1[1]) / 2), "r", pos="right", size="small", gap=7)
