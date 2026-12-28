"""S15, Chapter 7, fig:mom-contact (sec:mom-two-carts). Two carts in contact during a hit, the positive direction to
the right. (a) The push of cart 1 on cart 2, F_12, to the right, and the push of cart 2 on cart 1, F_21, to the left,
both from the face where the carts touch, of the same length (one stroke each: an interaction pair, as in S14
Chapter 8), inside the dashed boundary of the system of the two carts. (b) The two pushes against the time: at each
instant F_21 = -F_12, and both last the time of contact delta t, so the shaded areas (the impulses) are equal in size
and opposite in sign. The curves are a smooth bump, not data.
"""

import numpy as np

from _s15_06a import positive
from _s15_07a import dashed_box, pair_marks, trolley

from phb.figlib import figure, style
from phb.figlib import physics as ph

W, H, R = 0.8, 0.4, 0.08    # the carts
X1 = 0.55                   # the middle of cart 1; the carts touch at X1 + W / 2
YF = 0.24                   # the height of the two pushes
P = 0.32                    # the length of each push (not to scale)
C12, C21 = "series1", "series2"
T0, T, A = 0.25, 1.0, 0.4   # (b): the start and the length of the contact, the peak of the bump
TX, FY = 1.55, 0.6          # the ends of the two axes

ALT = ("Two panels. (a) Two carts touch on a level track, inside a dashed box marked system. From the face where "
       "they touch, an arrow points to the right into the right cart, marked F 1 2, and an arrow of the same length "
       "points to the left into the left cart, marked F 2 1. Each arrow has one small stroke across it. A thin "
       "arrow above, marked positive, points to the right. (b) A graph of F against t. The curve F 1 2 is a smooth "
       "hump above the t axis, and the curve F 2 1 is the same hump turned upside down below it. Both humps are "
       "shaded and start and end at the same times, and a mark above them is labelled delta t.")


def contact(a):
    ph.ground(a, 0.0, 1.95, 0.0)
    xc = X1 + W / 2
    trolley(a, X1, 0.0, w=W, h=H, r=R)
    trolley(a, xc + W / 2, 0.0, w=W, h=H, r=R)
    for v, col, lab in (((P, 0.0), C12, "F_{12}"), ((-P, 0.0), C21, "F_{21}")):
        ph.force(a, (xc, YF), v, color=col)
        pair_marks(a, (xc, YF), v)
        a.label((xc + 0.55 * v[0], YF + 0.03), lab, pos="above", gap=2, color=col)
    top = 1.5 * R + H + 0.2
    dashed_box(a, X1 - W / 2 - 0.07, 0.03, xc + W + 0.07, top)
    a.text((xc + W + 0.07, top - 0.08), "system", pos="right", gap=3)
    positive(a, (0.2, top + 0.12), 0.6)


def graph(b):
    b.path([(0.0, 0.0), (TX, 0.0)], color="ink", width=style.AXIS, arrow="->")
    b.path([(0.0, -FY), (0.0, FY)], color="ink", width=style.AXIS, arrow="->")
    b.label((TX, 0.0), "t", pos="right", gap=3)
    b.label((0.0, FY), "F", pos="above", gap=2)
    t = np.linspace(T0, T0 + T, 41)
    f = A * np.sin(np.pi * (t - T0) / T)
    for s, col in ((1.0, C12), (-1.0, C21)):
        pts = list(zip(t, s * f))
        b.path(pts, color=None, closed=True, fill=col + "!25")
        b.path(pts, color=col, width=style.CURVE)
    b.label((T0 + 0.82 * T, 0.75 * A), "F_{12}", pos="right", gap=3, color=C12)
    b.label((T0 + 0.82 * T, -0.75 * A), "F_{21}", pos="right", gap=3, color=C21)
    ph.dimension(b, (T0, A + 0.1), (T0 + T, A + 0.1), r"\Delta t", ext=False)


@figure("s15-07-contact", size=(4.6, 1.5), panels=2, ratios=(1.15, 1.0), alt=ALT)
def fig(a, b):
    a.caption = "the pushes"
    b.caption = "force against time"
    contact(a)
    graph(b)
