"""F1, Chapter 9, fig:pwl-exr-sierpinski. The first three steps k = 0 to 2 of the Sierpinski triangle: at each step
every filled triangle is cut into four by the midpoints of its sides, and the middle one is taken away, so step k has
3^k filled triangles of side 2^-k.
"""

import math

from phb.figlib import FULL, figure, tint

H = math.sqrt(3) / 2

ALT = ("Three equilateral triangles side by side, marked k = 0, 1 and 2. The first is filled. In the second, the "
       "triangle that joins the midpoints of the sides is white, and three filled triangles of half the side remain "
       "at the corners. In the third, the same is done to each of the three, and nine filled triangles of a quarter "
       "of the side remain.")


def tris(k):
    out = [((0.0, 0.0), 1.0)]
    for _ in range(k):
        out = [q for (x, y), s in out
               for q in (((x, y), s / 2), ((x + s / 2, y), s / 2), ((x + s / 4, y + s * H / 2), s / 2))]
    return out


@figure("f1-09-exr-sierpinski", size=(FULL, 1.9), alt=ALT)
def exr_sierpinski(c):
    w = 1.5
    for k in range(3):
        ox = k * (w + 0.35)
        c.polygon([(ox, 0), (ox + w, 0), (ox + w / 2, w * H)], fill="white", color="ink", width=0.5)
        for (x, y), s in tris(k):
            c.polygon([(ox + x * w, y * w), (ox + (x + s) * w, y * w), (ox + (x + s / 2) * w, (y + s * H) * w)],
                      fill=tint("accent", 0.45), color="accent", width=0.4)
        c.text((ox + w / 2, -0.06), f"$k = {k}$", pos="below")
