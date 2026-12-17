"""M1, Chapter 5, fig:summary-momentum. The three ideas of the first part of the chapter: impulse is the area
under F(t), the total momentum of an isolated system stays the same, and the centre of mass moves as one
particle under the outside forces."""

import math

from phb.figlib import FULL, figure, tint

from _m1_05 import ball, cm_mark

ALT = ("Three panels. Left: a force pulse against time; its shaded area is the impulse J, equal to the change of "
       "momentum. Middle: the momentum arrows of two bodies before and after a collision; head to tail they "
       "give the same total P. Right: a shell bursts in flight; the pieces fly apart but their centre of mass "
       "stays on the dashed parabola.")


@figure("m1-05-summary-momentum", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def summary(a, b, c):
    # (a) impulse as an area
    pts = [(3.0 * i / 60, 2.0 * math.sin(math.pi * i / 60)) for i in range(61)]
    a.region([(0, 0)] + pts + [(3.0, 0)], color="accent", k=0.8)
    a.path(pts, color="accent", width=1.2)
    a.arrow((0, 0), (3.6, 0), color="ink", width=0.5)
    a.arrow((0, 0), (0, 2.5), color="ink", width=0.5)
    a.label((3.6, 0), "t", pos="right")
    a.label((0, 2.5), "F", pos="left")
    a.label((1.5, 0.8), "\\mathbf{J} = \\Delta\\mathbf{p}", pos="center")
    a.caption = "impulse"
    # (b) the total momentum before and after
    a1, a2 = (1.6, 0.5), (0.4, 1.1)
    b1, b2 = (0.5, 1.3), (1.5, 0.3)
    for y0, (u, w) in ((2.0, (a1, a2)), (0.0, (b1, b2))):
        o = (0.0, y0)
        m = (o[0] + u[0], o[1] + u[1])
        e = (m[0] + w[0], m[1] + w[1])
        b.arrow(o, m, color="accent", width=1.1)
        b.arrow(m, e, color="accent", width=1.1, dash="dashed")
        b.arrow(o, e, color="ink", width=1.3, label="\\mathbf{P}", pos="above left")
    assert abs(a1[0] + a2[0] - b1[0] - b2[0]) < 1e-12 and abs(a1[1] + a2[1] - b1[1] - b2[1]) < 1e-12
    b.text((2.4, 3.0), "before", pos="right", size="footnotesize")
    b.text((2.4, 1.0), "after", pos="right", size="footnotesize")
    b.caption = "conservation"
    # (c) the centre of mass of a shell that bursts
    xs = [4.0 * i / 40 for i in range(41)]
    c.path([(x, 2.4 * x * (4 - x) / 4) for x in xs], color="muted", dash="dashed", width=0.8)
    c.arrow((0, 0), (4.4, 0), color="ink", width=0.5)
    pieces = ((3.3, 2.75), (1.6, 2.55), (2.6, 1.45))
    cm = (sum(p[0] for p in pieces) / 3, sum(p[1] for p in pieces) / 3)
    assert abs(cm[1] - 2.4 * cm[0] * (4 - cm[0]) / 4) < 1e-9
    c.point((2.0, 2.4), hollow=True)
    for p in pieces:
        ball(c, p, 0.08, color="accent")
        c.segment((2.0, 2.4), p, color="light", width=0.4)
    cm_mark(c, cm, r=0.1)
    c.label((3.4, 1.2), "M\\ddot{\\mathbf{R}} = \\mathbf{F}_\\text{ext}", pos="right", size="footnotesize")
    c.caption = "centre of mass"
