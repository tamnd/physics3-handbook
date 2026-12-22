"""F1, Chapter 6, fig:smy-exr-spillway. A cross-section of a model of a dam with a spillway, for exr:smy-spillway.
Water from the reservoir flows at the rate Q over the crest, at the depth H above it, down the face of the dam and
against a block at its foot. Not to scale.
"""

import math

from phb.figlib import FULL, figure, tint

ALT = ("A cross-section of a dam with a curved spillway face. On the left the water of a reservoir stands at a "
       "depth H above the crest of the dam, marked with a double arrow. An arrow marked Q in the water "
       "points to the crest. The water flows over the crest, down the curved face in a thin layer and along the "
       "floor to the right, where it hits a "
       "block marked block.")

CREST = (1.6, 1.6)


def face(t):
    """The spillway face from the crest down to the floor, a smooth curve for t from 0 to 1."""
    x = CREST[0] + 1.4 * t
    return (x, CREST[1] - 1.35 * (1 - math.cos(math.pi * t / 2)) ** 0.9)


@figure("f1-06-exr-spillway", size=(FULL, 2.2), alt=ALT)
def exr_spillway(c):
    dam = [(1.0, 0.25), (1.0, CREST[1] - 0.1), (CREST[0] - 0.25, CREST[1])] + [face(k / 40) for k in range(41)]
    c.path(dam + [(3.0, 0.25)], color="ink", width=0.8, closed=True, fill=tint("ink", 0.8))
    level = CREST[1] + 0.35
    layer = [face(k / 40) for k in range(41)]
    top = [(x + 0.04 * (1 - k / 40), y + 0.09 * (1 - 0.6 * k / 40)) for k, (x, y) in enumerate(layer)]
    # the surface falls from the level of the reservoir to the top of the layer at the crest along a half cosine,
    # which has zero slope at both ends, as the layer has at the crest, so the surface has no kink
    xa, xb, yb = CREST[0] - 0.7, top[0][0], top[0][1]
    drop = [(xa + (xb - xa) * k / 30, yb + (level - yb) * (1 + math.cos(math.pi * k / 30)) / 2) for k in range(30)]
    surface = [(0.1, level)] + drop + top + [(4.6, 0.33)]
    c.region([(0.1, 0.25)] + surface[:-len(top) - 1] + [top[0], CREST, (CREST[0] - 0.25, CREST[1]),
                                                         (1.0, CREST[1] - 0.1), (1.0, 0.25)], color="accent", k=0.8)
    c.region(top + [(4.6, 0.33), (4.6, 0.25)] + layer[::-1], color="accent", k=0.8)
    c.path([(0.1, 0.25), (5.0, 0.25)], color="ink", width=0.8)
    c.path(surface, color="accent", width=0.8)
    c.arrow((0.3, CREST[1]), (0.3, level), both=True, width=0.5)
    c.path([(0.2, CREST[1]), (CREST[0], CREST[1])], color="muted", width=0.4, dash="dashed")
    c.label((0.3, (CREST[1] + level) / 2), "H", pos="left", gap=2)
    # the arrow of the flow lies in the water above the top of the dam, below the surface
    qy = CREST[1] + 0.12
    c.arrow((0.5, qy), (1.2, qy), width=0.9)
    c.label((0.85, qy), "Q", pos="above", gap=1)
    c.path([(4.6, 0.25), (4.6, 0.6), (4.85, 0.6), (4.85, 0.25)], color="ink", width=0.8, closed=True, fill="white")
    c.text((4.72, 0.6), "block", pos="above", gap=3)
