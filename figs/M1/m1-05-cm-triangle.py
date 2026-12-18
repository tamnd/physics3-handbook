"""M1, Chapter 5, fig:cm-triangle. The centre of mass of a flat triangle from strips parallel to the base."""

from phb.figlib import HALF, figure, tint

from _m1_05 import cm_mark

ALT = ("A triangle with its base of length b on the x axis and its height h. A thin horizontal strip at height "
       "y has width b(1 - y/h) and thickness dy. The centre of mass is at height h/3, where the three medians "
       "meet.")


@figure("m1-05-cm-triangle", size=(HALF, 2.2), alt=ALT)
def tri(c):
    b, h, a = 4.0, 3.2, 1.3
    A, B, C = (0, 0), (b, 0), (a, h)
    c.region([A, B, C], color="accent", k=0.85, edge="accent")
    y, dy = 1.7, 0.2
    w0, w1 = a * y / h, b + (a - b) * y / h
    c.polygon([(w0, y), (w1, y), (w1 + (a - b) * dy / h, y + dy), (w0 + a * dy / h, y + dy)], color="ink",
              fill=tint("accent", 0.55), width=0.6)
    for p, q in ((A, ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)), (B, ((A[0] + C[0]) / 2, h / 2)),
                 (C, (b / 2, 0))):
        c.segment(p, q, color="muted", dash="dashed", width=0.4)
    G = ((0 + b + a) / 3, h / 3)
    cm_mark(c, G, r=0.12)
    c.label((w1, y + dy / 2), "\\mathrm{d}y", pos="right")
    c.brace((b + 0.25, h / 3), (b + 0.25, 0), "h/3")
    c.label((b / 2, 0), "b", pos="below")
    c.segment((a, h), (a, 0), color="ink", width=0.4)
    c.label((a, 0.1 * h), "h", pos="left")  # below the median from A
