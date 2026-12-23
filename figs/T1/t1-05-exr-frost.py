"""T1, Chapter 5, fig:htr-exr-frost. Two cars on a clear night, one in the open and one under a roof. A sketch.

The radiation up is long in both; the sky sends back less than it takes, the roof as much. The lengths of the arrows are
0.90 sigma T^4 for a car at 3 degrees C (0.52) and what it absorbs from a sky at -18 degrees C (0.38), to scale.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ASH = {t: 5.670374419e-8 * (t + 273.15) ** 4 for t in (3, -18)}
UP, SKY = 0.52, 0.52 * ASH[-18] / ASH[3]
assert round(SKY, 2) == 0.38
ALT = ("A sketch of two cars side by side on a clear night with stars. The car on the left stands in the open. A "
       "long arrow goes up from its roof, and a shorter one comes down from the sky. The car on the right stands "
       "under a flat roof on two posts. The arrow up from the car and the arrow down from the roof are equally "
       "long.")


def car(c, x):
    c.polygon([(x, 0.12), (x, 0.36), (x + 0.22, 0.4), (x + 0.42, 0.66), (x + 0.98, 0.66), (x + 1.2, 0.4), (x + 1.4, 0.34),
               (x + 1.4, 0.12)], fill=tint("series1", 0.6), color="ink", width=style.CTRL)
    c.polygon([(x + 0.33, 0.41), (x + 0.47, 0.6), (x + 0.93, 0.6), (x + 1.08, 0.41)], fill="white", color="ink", width=style.CTRL)
    for w in (0.32, 1.08):
        c.circle((x + w, 0.12), 0.115, fill=tint("ink", 0.3), color="ink", width=style.CTRL)


@figure("t1-05-exr-frost", size=(WIDE, 2.3), alt=ALT)
def frost(c):
    ph.ground(c, -0.2, 4.0)
    for x, down in ((0.05, SKY), (2.35, UP)):
        car(c, x)
        c.arrow((x + 0.58, 0.72), (x + 0.58, 0.72 + UP), color="series2", width=style.CURVE)
        c.arrow((x + 0.84, 0.72 + down), (x + 0.84, 0.72), color="series1", width=style.CURVE)
    c.polygon([(2.15, 1.32), (3.95, 1.32), (3.95, 1.42), (2.15, 1.42)], fill=tint("muted", 0.6), color="ink", width=style.CTRL)
    for x in (2.2, 3.85):
        c.polygon([(x, 0), (x + 0.05, 0), (x + 0.05, 1.32), (x, 1.32)], fill=tint("muted", 0.6), color="ink", width=style.CTRL)
    for x, y in ((0.1, 1.6), (0.45, 1.75), (0.85, 1.55), (1.3, 1.72), (1.65, 1.5), (1.9, 1.78), (2.5, 1.7), (3.1, 1.8), (3.7, 1.65)):
        c.point((x, y), color="ink", r=0.9)
