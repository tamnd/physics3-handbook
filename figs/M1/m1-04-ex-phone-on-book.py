"""M1, Chapter 4, fig:ex-phone-on-book. The worked example of the phone that slides off a tilted book.

Left: a phone on the cover of a book that one hand tilts; the angle is theta. Right: the free-body diagram of the phone
with the axis x down the cover and the axis y across it, away from the cover: the weight F_g, the normal force F_N across the cover, and the static friction
F_{f,s} up the cover. At the angle where the phone starts to slide, tan theta = mu_s; for mu_s = 0.35 that is 19.3 degrees.
"""

import math

from _m1_04 import FRICTION, NORMAL, WEIGHT, add, block_on, body_dot, force, ground, mul, polar, rot

from phb.figlib import WIDE, figure, style, tint

TH = math.degrees(math.atan(0.35))
assert abs(TH - 19.29) < 0.01
S = 1.3    # the length of the weight arrow

ALT = ("Left: a book lying on a table and raised at one end, with a phone on its cover; the angle theta between the "
       "cover and the table is marked. Right: the free-body diagram of the phone with an x axis down the cover and a y "
       "axis across it. The weight points straight down, the normal force points away from the cover, and the static "
       "friction points up the cover.")


@figure("m1-04-ex-phone-on-book", size=(WIDE, 2.2), panels=2, alt=ALT)
def phone(a, b):
    ground(a, -0.4, 3.6, 0)
    u = polar(1, TH)
    n = rot(u, 90)
    L = 3.2
    a.polygon([(0, 0), add((0, 0), mul(L, u)), add(mul(L, u), mul(0.35, n)), mul(0.35, n)],
              fill=tint("series1", 0.7), color="ink", width=style.VECTOR)
    a.segment(mul(L, u), (L * u[0], 0), color="muted", width=style.CTRL, dash="dashed")
    p = add(mul(1.9, u), mul(0.35, n))
    block_on(a, p, 0.9, 0.12, TH, fill=tint("ink", 0.6))
    a.arc((0, 0), 1.0, 0, TH, color="ink", width=style.CTRL)
    a.label(polar(1.0, TH / 2), "\\theta", pos="right", size="footnotesize")

    o = (0, 0)
    body_dot(b, o)
    gs, gc = S * math.sin(math.radians(TH)), S * math.cos(math.radians(TH))
    force(b, o, (0, -S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, o, mul(gc, n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(b, o, mul(gs, u), "\\mathbf{F}_{f,s}", color=FRICTION, pos="right")
    q = (-1.2, -1.2)
    b.arrow(q, add(q, mul(-0.7, u)), color="muted", width=style.CTRL, label="x", pos="below")
    b.arrow(q, add(q, mul(0.7, n)), color="muted", width=style.CTRL, label="y", pos="left")
