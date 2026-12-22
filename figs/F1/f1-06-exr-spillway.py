"""F1, Chapter 6, fig:smy-exr-spillway. A cross-section of a model of a dam with a spillway, for exr:smy-spillway.
Water from the reservoir flows at the rate Q over the crest, at the depth H above it, down the face of the dam and
against a block at its foot. Not to scale.
"""

import math

from phb.figlib import FULL, figure, tint

ALT = ("A cross-section of a dam with a curved spillway face. On the left the water of a reservoir stands at a "
       "depth H above the crest of the dam, marked with a double arrow. The water flows over the crest, marked Q "
       "with an arrow, down the curved face in a thin layer and along the floor to the right, where it hits a "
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
    c.region([(0.1, 0.25), (0.1, level), (CREST[0] - 0.3, level), (CREST[0] - 0.05, CREST[1] + 0.22), top[0],
              CREST, (CREST[0] - 0.25, CREST[1]), (1.0, CREST[1] - 0.1), (1.0, 0.25)], color="accent", k=0.8)
    c.region(top + [(4.6, 0.33), (4.6, 0.25)] + layer[::-1], color="accent", k=0.8)
    c.path([(0.1, 0.25), (5.0, 0.25)], color="ink", width=0.8)
    c.path([(0.1, level), (CREST[0] - 0.3, level), (CREST[0] - 0.05, CREST[1] + 0.22)] + top + [(4.6, 0.33)],
           color="accent", width=0.8)
    c.arrow((0.75, CREST[1]), (0.75, level), both=True, width=0.5)
    c.path([(0.65, CREST[1]), (CREST[0], CREST[1])], color="muted", width=0.4, dash="dashed")
    c.label((0.75, (CREST[1] + level) / 2), "H", pos="left", gap=2)
    c.arrow((CREST[0] - 0.05, level + 0.15), (CREST[0] + 0.45, level + 0.05), width=0.9)
    c.label((CREST[0] + 0.45, level + 0.05), "Q", pos="right", gap=2)
    c.path([(4.6, 0.25), (4.6, 0.6), (4.85, 0.6), (4.85, 0.25)], color="ink", width=0.8, closed=True, fill="white")
    c.text((4.72, 0.6), "block", pos="above", gap=3)
