"""R1, Chapter 1, fig:gal-exr-rain, for exr:gal-rain. Rain falls straight down at 8.0 m/s (grey streaks) on a
cyclist who rides to the right at 5.0 m/s. At the right, the triangle of velocities of the rain relative to the
cyclist: 8.0 m/s down and 5.0 m/s back, their sum on a slant that comes from in front, at alpha from the vertical.
The triangle is drawn to scale: tan(alpha) = 5.0 / 8.0, alpha = 32.0 degrees, the slant 9.43 m/s (the answers).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

DOWN, RIDE = 8.0, 5.0
assert round(math.degrees(math.atan(RIDE / DOWN)), 1) == 32.0 and round(math.hypot(DOWN, RIDE), 2) == 9.43
K = 0.12                           # drawing units per m/s in the triangle

ALT = ("A cyclist rides to the right at 5.0 metres per second under rain that falls straight down. At the right a "
       "triangle of arrows: 8.0 metres per second straight down, then 5.0 metres per second to the left, and the "
       "slanted sum from the top, which shows the rain coming from in front at the angle alpha from the vertical.")


@figure("r1-01-exr-rain", size=(WIDE, 2.2), alt=ALT)
def rain(c):
    for x in (-0.9, -0.45, 0.0, 0.45, 0.9, 1.35):
        for y0 in (1.55, 1.05):
            c.segment((x, y0), (x, y0 - 0.3), color="muted", width=style.CONSTR)
    c.segment((-1.1, -0.25), (1.6, -0.25), color="ink", width=1.0)
    # the bicycle and its rider
    for x in (0.0, 0.8):
        c.circle((x, 0.0), 0.25, color="ink", width=1.1)
    c.path([(0.0, 0.0), (0.3, 0.35), (0.65, 0.35), (0.8, 0.0)], color="ink", width=1.1)
    c.path([(0.3, 0.35), (0.4, 0.0)], color="ink", width=1.1)
    c.path([(0.3, 0.4), (0.38, 0.8), (0.62, 0.55)], color="ink", width=1.2)
    c.circle((0.42, 0.92), 0.09, color="ink", width=1.2)
    c.arrow((0.1, -0.5), (0.1 + RIDE * K, -0.5), color="ink", width=style.VECTOR)
    c.label((0.1 + RIDE * K, -0.5), r"5.0\ \mathrm{m/s}", pos="right", gap=3)
    c.arrow((-0.75, 0.6), (-0.75, 0.6 - 0.45), color="muted", width=style.VECTOR)
    c.label((-0.75, 0.4), r"8.0\ \mathrm{m/s}", pos="left", gap=3)
    # the triangle of velocities relative to the cyclist
    p0 = np.array([2.6, 1.3])
    q = p0 + (0, -DOWN * K)
    r = q + (-RIDE * K, 0)
    c.arrow(p0, q, color="ink", width=style.VECTOR)
    c.label(p0 + (0, -DOWN * K / 2), r"8.0\ \mathrm{m/s}", pos="right", gap=3)
    c.arrow(q, r, color="ink", width=style.VECTOR)
    c.label((q + r) / 2, r"5.0\ \mathrm{m/s}", pos="below", gap=3)
    c.arrow(p0, r, color="accent", width=style.VECTOR)
    c.angle(p0, r, q, label=r"\alpha", r=18)
    c.text(p0 + (-0.3, 0.2), "relative to the cyclist", pos="center")
