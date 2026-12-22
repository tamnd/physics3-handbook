"""A1, Chapter 4, fig:tel-ao-loop. The loop of adaptive optics, a sketch not to scale.

The light of a star arrives with a wrinkled wavefront. After the telescope it meets a deformable mirror, whose shape
is set by actuators behind it. A beam splitter sends part of the light to a wavefront sensor, which measures the
wrinkles that are left; a computer turns them into new settings of the actuators, many hundreds of times a second
(Keck: up to 1000 times a second). The rest of the light, with a flat wavefront, goes to the camera.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

ALT = ("A sketch, not to scale, of adaptive optics. Light from a star comes in from the left with a wrinkled "
       "wavefront, passes the telescope and falls on a deformable mirror with actuators behind it. The mirror "
       "sends the light down to a beam splitter. Part goes on down to a wavefront sensor, which feeds a computer, "
       "and the computer drives the actuators of the mirror. The other part, now with a flat wavefront, goes to "
       "the camera.")


def box(c, x, y, w, h, words):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="ink", width=0.6, fill=tint("muted", 0.85))
    c.text((x, y), words)


@figure("a1-04-ao-loop", size=(WIDE, 2.4), alt=ALT)
def ao_loop(c):
    hb = 0.32                                      # half width of the beam
    ys = np.linspace(-0.55, 0.55, 40)
    c.path([(0.2 + 0.07 * math.sin(9 * y) + 0.04 * math.sin(23 * y), y) for y in ys], color="accent", width=0.9)
    c.text((0.2, 0.55), "wrinkled wavefront", pos="above", gap=2)
    c.arrow((-0.4, 0), (0.0, 0), color="accent", width=0.6)
    ys = np.linspace(-0.6, 0.6, 41)
    c.path([(1.2 + 0.09 * (1 - (y / 0.6) ** 2), y) for y in ys] + [(1.2 - 0.09 * (1 - (y / 0.6) ** 2), y) for y in ys[::-1]],
           color="ink", width=0.6, closed=True, fill=tint("muted", 0.8))
    c.text((1.2, -0.6), "telescope", pos="below", gap=2)
    xm, ym = 3.6, 0.0                              # the deformable mirror, along (1, -1)
    for y in (-hb, hb):
        x = xm - y                                 # where the ray meets the mirror, y = -(x - xm)
        c.path([(1.3, y * 0.55), (x, y), (x, -1.5 + (x - xm))], color="accent", width=0.5)
    c.path([(xm - 0.45, 0.45), (xm + 0.45, -0.45)], color="ink", width=1.6)
    for t in (-0.3, -0.1, 0.1, 0.3):
        p = np.array([xm + t, -t])
        c.segment(p + (0.04, 0.04), p + (0.3, 0.3), color="ink", width=0.6)
    c.text((xm + 0.15, 0.55), "deformable mirror", pos="above", gap=2)
    ys_ = -1.5                                      # the beam splitter, along (1, 1)
    c.path([(xm - 0.42, ys_ - 0.42), (xm + 0.42, ys_ + 0.42)], color="ink", width=0.8)
    c.text((xm + 0.42, ys_ + 0.42), "beam splitter", pos="right", gap=2)
    for x in (xm - hb, xm + hb):
        c.path([(x, ys_ + (x - xm)), (x, -2.3)], color="accent", width=0.5)
    for y in (ys_ - hb, ys_ + hb):
        c.path([(xm + (y - ys_), y), (2.2, y)], color="accent", width=0.5)
    c.segment((2.55, ys_ - hb), (2.55, ys_ + hb), color="accent", width=0.9)
    c.arrow((2.4, ys_), (2.0, ys_), color="accent", width=0.6)
    box(c, 1.4, ys_, 1.1, 0.45, "camera")
    box(c, xm, -2.6, 1.8, 0.45, "wavefront sensor")
    box(c, 5.5, -2.6, 1.0, 0.45, "computer")
    c.arrow((xm + 0.9, -2.6), (5.0, -2.6), color="ink", width=0.6)
    c.path([(5.5, -2.375), (5.5, 0.5), (xm + 0.6, 0.5)], color="ink", width=0.6, arrow="->")
    c.text((0.0, -2.6), "not to scale", pos="right", color="muted")
