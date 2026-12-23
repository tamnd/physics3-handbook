"""E3, Chapter 4, fig:opi-exr-immersion (exercise exr:opi-immersion). Not to scale, in drawing units: a point object at
the bottom of a cover glass (n = 1.52) of thickness T, a gap of G above it and the flat front of the objective.
Rays leave the object at 0, +-25 and +-50 degrees from the normal (Snell's law, asserted):
(a) air in the gap: the rays at 25 degrees leave at 40 degrees; the rays at 50 degrees are totally reflected (drawn
back down part of the way).
(b) oil (n = 1.515) in the gap: every ray goes on almost straight into the objective.
The figure shows the data of the exercise only; it does not mark the critical angle or the angles in the oil.
"""

import math

import numpy as np

from _e3_04 import W, glass, mark, ray, unit  # noqa: F401
from phb.figlib import figure, style

N_GLASS, N_OIL = 1.52, 1.515
T, G = 1.6, 0.9
HALF = 4.1                     # the half-width of the cover glass
LENS = 3.15                    # the half-width of the front of the objective
ANGLES = (-50.0, -25.0, 0.0, 25.0, 50.0)
assert N_GLASS * math.sin(math.radians(50)) > 1.0          # the ray at 50 degrees cannot leave into air

ALT = ("Two drawings of rays from a small object under a cover glass of index 1.52, with an objective above. Rays "
       "leave the object straight up, at 25 degrees and at 50 degrees from the normal. (a) A dry objective, with air "
       "above the glass. The rays at 25 degrees bend away from the normal into the air. The rays that meet the top "
       "of the glass at 50 degrees are reflected back down, so only a narrow cone of rays reaches the objective. (b) "
       "Oil of nearly the index of the glass fills the gap. All the rays, those at 50 degrees too, go on almost "
       "straight into the objective.")


def _scene(c, n_gap, gap_text):
    y_lens = T + G
    c.region([(-HALF, -0.45), (HALF, -0.45), (HALF, 0.0), (-HALF, 0.0)], color="muted", k=0.9)
    glass(c, [(-HALF, 0.0), (HALF, 0.0), (HALF, T), (-HALF, T)], k=0.75)
    c.segment((-HALF, 0.0), (HALF, 0.0), color="ink", width=style.CTRL)
    c.segment((-HALF, T), (HALF, T), color="ink", width=style.VECTOR)
    if n_gap > 1.2:
        c.region([(-HALF, T), (HALF, T), (HALF, y_lens), (-HALF, y_lens)], color="accent", k=0.9)
    # the front of the objective: a flat face and a domed back, in a dark barrel
    xs = np.linspace(-LENS, LENS, 41)
    dome = [(x, y_lens + 0.18 + 0.45 * (1 - (x / LENS) ** 2)) for x in xs]
    lens_pts = [(-LENS, y_lens), (LENS, y_lens)] + dome[::-1]
    glass(c, lens_pts, k=0.7)
    c.polygon(lens_pts, color="ink", width=style.VECTOR)
    for sg in (1, -1):
        c.segment((sg * (LENS + 0.12), y_lens), (sg * (LENS + 0.12), y_lens + 1.0), color="ink", width=style.CURVE)
    c.text((0.0, y_lens + 1.0), "objective", pos="above")
    c.text((-HALF + 0.15, T + G / 2), gap_text, pos="right")
    c.label((-HALF + 0.15, 0.32), "n = 1.52", pos="right")
    c.point((0.0, 0.0), r=1.6)
    for a in ANGLES:
        t = math.radians(a)
        top = np.array([T * math.tan(t), T])
        s = N_GLASS * math.sin(t) / n_gap
        if abs(s) > 1.0:
            assert n_gap == 1.0 and abs(a) == 50.0
            back = top + 0.75 * T * np.array([math.tan(t), -1.0])
            ray(c, (0.0, 0.0), top, width=style.VECTOR, at=0.5)
            ray(c, top, back, width=style.VECTOR, at=0.6)
            continue
        t2 = math.asin(s)
        end = top + G * np.array([math.tan(t2), 1.0])
        assert abs(end[0]) < LENS
        if n_gap > 1.2:
            assert abs(math.degrees(t2) - a) < 0.5         # almost straight on
        elif a:
            assert 39.0 < abs(math.degrees(t2)) < 41.0      # the rays at 25 degrees leave at about 40
        ray(c, (0.0, 0.0), top, width=style.VECTOR, at=0.5)
        c.segment(top, end, color="accent", width=style.VECTOR)
    # 50 degrees, at the object, between the normal and the ray
    r = 17.0
    mark(c, (0.0, 0.0), (0.0, 1.0), (math.tan(math.radians(50)), 1.0), None, r=r)
    ru = r / 72.0 / 0.3
    c.label((ru * math.sin(math.radians(50)), ru * math.cos(math.radians(50))), r"50^\circ", pos="below right")


@figure("e3-04-exr-immersion", size=(W(1.0), 2.0), panels=2, alt=ALT)
def immersion(a, b):
    _scene(a, 1.0, "air")
    a.caption = "a dry objective"
    _scene(b, N_OIL, "oil")
    b.caption = "an oil immersion objective"
