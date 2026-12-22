"""F1, Chapter 1, fig:fer-exr-crowd. A concert square of 100 m by 80 m with the stage and a sample square of 5 m by
5 m, and the sample seen from above with 50 heads.

The positions of the heads are simulated: points drawn at random in the square, each at least 0.4 m from the others,
with a fixed seed.
"""

import random

from phb.figlib import WIDE, figure, tint

HEADS, SEED, GAP = 50, 1976, 0.4
rng = random.Random(SEED)
PTS = []
while len(PTS) < HEADS:
    p = (rng.uniform(0.2, 4.8), rng.uniform(0.2, 4.8))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= GAP**2 for q in PTS):
        PTS.append(p)
assert len(PTS) == 50

ALT = ("Two panels. Panel a: a rectangle 100 m wide and 80 m from front to back, with a dark bar marked stage along the top side "
       "and a small square inside marked sample. Panel b: a square 5 m by 5 m, seen from above, with 50 dots spread "
       "over it, one for each head.")


@figure("f1-01-exr-crowd", size=(WIDE, 2.2), panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def crowd(a, b):
    a.rounded_rect(0, 0, 100, 80, 0.5, color="ink", width=0.6, fill=tint("accent", 0.9))
    a.polygon([(20, 80), (80, 80), (80, 86), (20, 86)], fill="ink", color="ink", width=0.4)
    a.text((50, 86), "stage", pos="above")
    a.polygon([(45, 35), (50, 35), (50, 40), (45, 40)], fill="accent", color="accent", width=0.6)
    a.text((50, 37.5), "sample", pos="right")
    a.text((50, 0), "100 m", pos="below")
    a.text((0, 40), "80 m", pos="left")
    a.caption = "the square"
    b.rounded_rect(0, 0, 5, 5, 0.03, color="accent", width=0.8, fill="white")
    for p in PTS:
        b.circle(p, 0.13, color="ink", width=0.4, fill=tint("ink", 0.55))
    b.text((2.5, 0), "5 m", pos="below")
    b.text((0, 2.5), "5 m", pos="left")
    b.caption = "the sample"
