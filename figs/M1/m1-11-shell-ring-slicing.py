"""M1, Chapter 11, fig:shell-ring-slicing. The thin shell of radius R cut into rings about the line OP. The ring at
the angle theta has the width R dtheta and the radius R sin theta; each of its points is at the distance s from P, and
the line to P makes the angle alpha with OP. Side view; the rings are drawn as narrow ellipses."""

import math

from phb.figlib import WIDE, figure, style

R, D = 1.6, 3.9
TH, DTH = math.radians(55), math.radians(12)

ALT = ("A circle of radius R, the side view of a thin spherical shell with centre O, and a point P outside it on a "
       "line through O, at the distance r. A thin ring of the shell is shaded: it lies at the angle theta from the "
       "line OP and has the width R d-theta. A line joins a point of the ring to P; it has the length s and makes "
       "the angle alpha with OP.")


def ring(th):
    x, h = R * math.cos(th), R * math.sin(th)
    w = 0.22 * h
    pts = [(x + w * math.cos(t), h * math.sin(t)) for t in [2 * math.pi * k / 80 for k in range(81)]]
    return pts


@figure("m1-11-shell-ring-slicing", size=(WIDE, 2.5), alt=ALT)
def rings(c):
    O, P = (0.0, 0.0), (D, 0.0)
    c.circle(O, R, color="ink", width=style.CURVE)
    a, b = ring(TH), ring(TH + DTH)
    c.path(a, color="accent", width=style.CTRL)
    c.path(b, color="accent", width=style.CTRL)
    up = [(R * math.cos(t), R * math.sin(t)) for t in [TH + DTH * k / 20 for k in range(21)]]
    dn = [(R * math.cos(t), -R * math.sin(t)) for t in [TH + DTH * k / 20 for k in range(21)]]
    c.region(up + list(reversed([(R * math.cos(t) + 0.0, R * math.sin(t) - 0.08) for t in
                                  [TH + DTH * k / 20 for k in range(21)]])), color="accent", k=0.3)
    c.region(dn + list(reversed([(R * math.cos(t), -R * math.sin(t) + 0.08) for t in
                                  [TH + DTH * k / 20 for k in range(21)]])), color="accent", k=0.3)
    Q = (R * math.cos(TH), R * math.sin(TH))
    c.segment(O, P, color="ink", width=style.VECTOR)
    c.segment(O, Q, color="ink", width=style.VECTOR)
    c.segment(Q, P, color="ink", width=style.VECTOR)
    c.point(O, "O", pos="below left")
    c.point(P, "P", pos="right")
    c.label(((O[0] + Q[0]) / 2, (O[1] + Q[1]) / 2), "R", pos="above left")
    c.label(((Q[0] + P[0]) / 2, (Q[1] + P[1]) / 2), "s", pos="above right")
    c.angle(O, P, Q, label=r"\theta", r=16)
    c.angle(P, Q, (0.0, 0.0), label=r"\alpha", r=26)
    q2 = (R * math.cos(TH + DTH), R * math.sin(TH + DTH))
    c.label(((Q[0] + q2[0]) / 2, (Q[1] + q2[1]) / 2), r"R\,\mathrm{d}\theta", pos="above left", gap=11)
    c.label((D / 2 + 0.6, 0), "r", pos="below", gap=4)
    c.label((Q[0], -R * math.sin(TH)), r"\text{ring, radius } R\sin\theta", pos="below", gap=14, color="accent")
