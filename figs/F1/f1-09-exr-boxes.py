"""F1, Chapter 9, fig:pwl-exr-boxes. A made-up smooth wavy line across a square (_f1_09.exr_curve), drawn twice: over a
grid of 8 by 8 boxes and over a grid of 16 by 16. The boxes that the line touches are shaded (_f1_09.EXR_BOX).
"""

from phb.figlib import WIDE, figure, tint

from _f1_09 import EXR_BOX, EXR_PTS

ALT = ("Two equal squares side by side, each with the same smooth wavy line from the left side to the right side. "
       "The left square is cut by a grid into 8 by 8 boxes, and the right square into 16 by 16. In each square the "
       "boxes that the line passes through are shaded, a band of boxes that follows the line.")


@figure("f1-09-exr-boxes", size=(WIDE, 2.2), alt=ALT)
def exr_boxes(c):
    s = 1.9
    for k, n in enumerate((8, 16)):
        ox = k * (s + 0.4)
        e = s / n
        for i, j in EXR_BOX[n]:
            c.polygon([(ox + i * e, j * e), (ox + (i + 1) * e, j * e), (ox + (i + 1) * e, (j + 1) * e),
                       (ox + i * e, (j + 1) * e)], fill=tint("accent", 0.75), color="accent", width=0.2)
        for t in range(n + 1):
            c.path([(ox + t * e, 0), (ox + t * e, s)], color="muted", width=0.3)
            c.path([(ox, t * e), (ox + s, t * e)], color="muted", width=0.3)
        c.path([(ox + x * s, y * s) for x, y in EXR_PTS[::50]], color="ink", width=0.8)
        c.text((ox + s / 2, -0.06), f"{n} by {n}", pos="below")
