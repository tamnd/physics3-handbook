"""F2, Chapter 5, fig:bdg-rss-triangle. The root sum of squares as a length.

(a) A right triangle with sides 0.3 and 0.4: its hypotenuse is 0.5, and the path along the two sides is 0.7.
(b) A box with edges 1.2, 0.4 and 0.3, drawn in oblique perspective: its diagonal is 1.3. The asserts check the
numbers that the caption prints.
"""

import math

from phb.figlib import FULL, figure, style

A, B = 0.3, 0.4
E = (1.2, 0.4, 0.3)
assert round(math.hypot(A, B), 10) == 0.5 and round(A + B, 10) == 0.7
assert round(math.sqrt(sum(e * e for e in E)), 10) == 1.3

ALT = ("Two drawings. (a) A right triangle with a horizontal side labelled 0.4 and a vertical side labelled 0.3; "
       "the hypotenuse, labelled 0.5, is drawn thick, and a note says that the path along the two sides is 0.7. "
       "(b) A box drawn in perspective with edges labelled 1.2, 0.4 and 0.3, and a thick diagonal from one corner "
       "to the far corner, labelled 1.3.")

S = 4.0            # drawing units per unit of uncertainty in (a)
K = 1.6            # drawing units per unit in (b)
OB = (0.5, 0.35)   # the oblique direction of depth in (b)


@figure("f2-05-rss-triangle", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def rss(a, b):
    p0, p1, p2 = (0, 0), (B * S, 0), (B * S, A * S)
    a.polygon([p0, p1, p2], color=None, width=style.CTRL, fill=None)
    a.segment(p0, p1, color="ink", width=style.VECTOR)
    a.segment(p1, p2, color="ink", width=style.VECTOR)
    a.segment(p0, p2, color="accent", width=style.CURVE)
    q = 0.12
    a.path([(p1[0] - q, 0), (p1[0] - q, q), (p1[0], q)], color="ink", width=style.CTRL)
    a.label((B * S / 2, 0), "0.4", pos="below", gap=3)
    a.label((B * S, A * S / 2), "0.3", pos="right", gap=3)
    a.label((B * S / 2, A * S / 2), "0.5", pos="above left", gap=3, color="accent")
    a.label((B * S / 2, -0.38), r"\text{along the sides: } 0.4 + 0.3 = 0.7", pos="below", gap=0)
    a.caption = "two contributions"

    lx, ly, lz = (e * K for e in E)          # width, depth, height

    def P(x, y, z):
        return (x + OB[0] * y / (E[1] * K) * ly * 0.9, z + OB[1] * y / (E[1] * K) * ly * 0.9)

    corners = {(i, j, k): P(i * lx, j * ly, k * lz) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    hidden = {(0, 1, 0)}
    for u in corners:
        for v in corners:
            if u < v and sum(abs(u[t] - v[t]) for t in range(3)) == 1:
                dash = "dashed" if (u in hidden or v in hidden) else None
                b.segment(corners[u], corners[v], color="ink" if not dash else "muted", width=style.CTRL,
                          dash=dash)
    b.segment(corners[(0, 0, 0)], corners[(1, 1, 1)], color="accent", width=style.CURVE)
    b.label(((corners[(0, 0, 0)][0] + corners[(1, 0, 0)][0]) / 2, 0), "1.2", pos="below", gap=3)
    b.label(((corners[(1, 0, 0)][0] + corners[(1, 1, 0)][0]) / 2, (corners[(1, 0, 0)][1] + corners[(1, 1, 0)][1]) / 2),
            "0.4", pos="below right", gap=2)
    b.label((corners[(0, 0, 0)][0], lz / 2), "0.3", pos="left", gap=3)
    m = ((corners[(0, 0, 0)][0] + corners[(1, 1, 1)][0]) / 2, (corners[(0, 0, 0)][1] + corners[(1, 1, 1)][1]) / 2)
    b.label(m, "1.3", pos="above left", gap=4, color="accent")
    b.caption = "three contributions"
