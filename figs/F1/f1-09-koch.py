"""F1, Chapter 9, fig:pwl-koch. The first four steps k = 0 to 3 of the Koch curve: at each step every segment is cut in
three, and the middle third is replaced by two sides of an equilateral triangle. The curve has 4^k segments of length
3^-k, so its length is (4/3)^k of the first segment.
"""

import math

from phb.figlib import FULL, figure


def koch(k):
    pts = [(0.0, 0.0), (1.0, 0.0)]
    for _ in range(k):
        out = [pts[0]]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            dx, dy = (bx - ax) / 3, (by - ay) / 3
            p, q = (ax + dx, ay + dy), (ax + 2 * dx, ay + 2 * dy)
            r = (p[0] + dx / 2 - dy * math.sqrt(3) / 2, p[1] + dy / 2 + dx * math.sqrt(3) / 2)
            out += [p, r, q, (bx, by)]
        pts = out
    return pts


ALT = ("Four curves in two rows, each 2.3 inches wide. Top left, k = 0: a straight segment, marked length 1. Top "
       "right, k = 1: the middle third of the segment is replaced by a pointed bump of two equal sides; length 4/3. "
       "Bottom left, k = 2: each of the four segments has its own smaller bump; length 16/9. Bottom right, k = 3: "
       "each of the 16 segments has a still smaller bump, and the curve looks rough; length 64/27.")

LEN = ["1", "4/3", "16/9", "64/27"]


@figure("f1-09-koch", size=(FULL, 2.3), alt=ALT)
def koch_steps(c):
    w = 2.3
    for k in range(4):
        ox, oy = (k % 2) * (w + 0.5), (1 - k // 2) * 1.1
        c.path([(ox + x * w, oy + y * w) for x, y in koch(k)], color="ink", width=0.8)
        c.text((ox + w / 2, oy - 0.05), f"$k = {k}$, length ${LEN[k]}$", pos="below")
