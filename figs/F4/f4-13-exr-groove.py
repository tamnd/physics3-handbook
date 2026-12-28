"""F4, Chapter 13, fig:var-exr-groove. A marble in two channels, cut across, for exr:var-groove.

The marble has the radius r = 8 mm. (a) A round channel of radius 11 mm, wider than the marble: it touches at the
bottom, and the line about which it rolls (accent, through the contact, at right angles to the track) is r below
its centre. (b) A channel with flat walls at 90 degrees: the centre sits r sqrt 2 = 11.3 mm above the corner, the
contacts are on the two walls, and the line through them (accent) is r_c = r/sqrt 2 = 5.66 mm below the centre.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

RB, BORE = 8.0, 11.0
CY_V = RB * math.sqrt(2)
CON = RB / math.sqrt(2)
assert round(CY_V, 2) == 11.31 and round(CY_V - CON, 2) == 5.66 == round(CON, 2)

ALT = ("(a) A cut across a round channel, a half circle open upward, with a smaller circle, the marble, resting "
       "at its bottom. A horizontal accent line through the point of contact marks the line about which the "
       "marble rolls, a full radius r below its centre. (b) A cut across a channel whose two flat walls meet at a "
       "right angle at the bottom. The marble touches both walls, and the accent line through the two contacts "
       "lies r_c, about 0.71 of the radius, below its centre.")


@figure("f4-13-exr-groove", size=(WIDE, 2.2), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def groove(a, b):
    t = np.radians(np.linspace(180, 360, 90))
    outer = np.stack([(BORE + 4) * np.cos(t), (BORE + 4) * np.sin(t)], axis=1)
    inner = np.stack([BORE * np.cos(t[::-1]), BORE * np.sin(t[::-1])], axis=1)
    a.path(np.vstack([outer, inner]), color="ink", width=style.CTRL, closed=True, fill=tint("muted", 0.75))
    c = (0.0, -BORE + RB)
    a.circle(c, RB, color="ink", width=style.CTRL, fill=tint("ink", 0.88))
    a.path([(-9.5, -BORE), (9.5, -BORE)], color="accent", width=style.CTRL, dash="dashed")
    a.point(c, r=1.6)
    a.point((0, -BORE), r=2.0, color="accent")
    ph.dimension(a, c, (0, -BORE), "r", offset=0.0)
    a.caption = "round channel"

    w = 15.0
    b.region([(-w, w), (0, 0), (w, w), (w + 3, w), (w + 3, -3), (-w - 3, -3), (-w - 3, w)], color="muted", k=0.75,
             edge="ink")
    b.path([(-w, w), (0, 0), (w, w)], color="ink", width=style.CTRL)
    b.right_angle((0, 0), (-1, 1), (1, 1))
    cv = (0.0, CY_V)
    b.circle(cv, RB, color="ink", width=style.CTRL, fill=tint("ink", 0.88))
    b.path([(-9.5, CON), (9.5, CON)], color="accent", width=style.CTRL, dash="dashed")
    b.point(cv, r=1.6)
    for s in (-1, 1):
        b.point((s * CON, CON), r=2.0, color="accent")
    b.path([cv, (CON, CON)], color="ink", width=style.GRID)
    b.label((CON / 2, (CY_V + CON) / 2), "r", pos="above right", gap=1.5)
    ph.dimension(b, (-1.2, CON), (-1.2, CY_V), "r_\\mathrm{c}", offset=0.0)
    b.caption = "walls at $90^\\circ$"
