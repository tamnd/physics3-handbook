"""T1, Chapter 8, fig:ent-parking. Two rules that forbid a direction.

(a) Parking seen from above, 1 unit = 1 m. The car, 4.3 m by 1.8 m, stands at 1 beside the gap. It rolls straight forward
to 2. Then it goes back in an S of two arcs of radius 5 m and angle alpha, with 2 R (1 - cos alpha) = 2.2 m, to 3. The
second move brings it back by 2 R sin alpha = 6.26 m, the length of the first. Asserted. (b) Sheets of fixed entropy,
a drawing: a reversible path without heat stays in its sheet.
"""

import math

from _t1_08 import GREY, PALE, SOFT, rect

from phb.figlib import FULL, figure, style

RAD, SHIFT = 5.0, 2.2
AL = math.acos(1 - SHIFT / (2 * RAD))
ROLL = 2 * RAD * math.sin(AL)
assert round(2 * RAD * (1 - math.cos(AL)), 6) == SHIFT and round(ROLL, 2) == 6.26

ALT = ("Two drawings. (a) A street seen from above. Two parked cars stand at the kerb with a gap between them. A car "
       "at 1 stands in the street beside the gap. A straight arrow takes it forward to 2, beside the front car, and a "
       "curved arrow in the shape of an S takes it back into the gap, at 3. (b) Three sheets lie one above the "
       "other, marked S one, S two and S three. A curved arrow runs from a point along the middle sheet. "
       "An open circle just above the point, off the sheet, cannot be reached.")

K = 0.165                          # inches for a metre


@figure("t1-08-parking", size=(FULL, 2.2), panels=2, ratios=(1.35, 1.0), alt=ALT)
def parking(a, b):
    def p(x, y):
        return (K * x, K * y)

    def car(x, y, **kw):
        (x0, y0), (x1, y1) = p(x - 2.15, y - 0.9), p(x + 2.15, y + 0.9)
        a.rounded_rect(x0, y0, x1, y1, 0.05, **kw)

    a.path([p(-7.3, -3.3), p(8.6, -3.3)], color="ink", width=style.VECTOR)
    for x in (-5.0, 5.9):
        car(x, -SHIFT, fill=GREY, color="ink", width=style.CTRL)
    car(ROLL, 0, fill="white", color="muted", width=style.CTRL)
    car(0, 0, fill="white", color="ink", width=style.VECTOR)
    car(0, -SHIFT, fill=SOFT, color="ink", width=style.VECTOR)
    a.arrow(p(0.5, 0.0), p(ROLL - 0.1, 0.0), color="ink", width=style.VECTOR)
    # the S: from (ROLL, 0) back to (0, -SHIFT)
    pts = []
    for i in range(13):
        t = AL * i / 12
        pts.append((ROLL - RAD * math.sin(t), -RAD * (1 - math.cos(t))))
    mid = pts[-1]
    for i in range(1, 13):
        t = AL * (1 - i / 12)
        pts.append((RAD * math.sin(t), -SHIFT + RAD * (1 - math.cos(t))))
    assert abs(mid[0] - ROLL / 2) < 1e-9 and abs(mid[1] + SHIFT / 2) < 1e-9
    a.path([p(*q) for q in pts], color="accent", width=style.CURVE, arrow="->")
    a.label(p(-0.2, 0.0), "1", pos="left", gap=3)
    a.label(p(ROLL + 0.1, 0.05), "2", pos="right", gap=3)
    a.label(p(-0.2, -SHIFT), "3", pos="left", gap=3)
    a.caption = "the wheels of a car"

    def q(u, v, h):
        return (1.15 * u + 0.45 * v, 0.33 * v + 0.12 * math.sin(2.4 * u) + h)

    for j, h in enumerate((0.0, 0.42, 0.84), 1):
        us = [i / 12 for i in range(13)]
        edge = [q(u, 0, h) for u in us] + [q(u, 1, h) for u in reversed(us)]
        b.polygon(edge, fill=SOFT if j == 2 else PALE, color="ink", width=style.CTRL)
        b.label(q(1, 0.5, h), f"S_{j}", pos="right", gap=10)
    s = [q(0.22 + 0.6 * i / 10, 0.35 + 0.25 * math.sin(3.4 * i / 10), 0.42) for i in range(11)]
    b.path(s, color="accent", width=style.CURVE, arrow="->")
    b.circle(s[0], 0.028, color="ink", width=style.CTRL, fill="ink")
    b.circle((s[0][0], s[0][1] + 0.20), 0.028, color="ink", width=style.VECTOR, fill="white")
    b.caption = "no heat"
