"""F4, Chapter 10, fig:bsl-exr-dome. The round room of exr:bsl-dome: half a ball of radius 5.0 m on a hard floor.

A cut through the centre: the dome as an arc of radius 1 above a thick floor line, the image of the room below the
floor as a dashed arc, and a radius drawn at 40 deg with its length. Words name the room, its image and the floor.
"""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A half circle standing on a thick horizontal line, the floor; the inside is lightly shaded and labelled room. "
       "A radius from the middle of the floor to the dome is marked 5.0 metres. Below the floor a dashed half "
       "circle, labelled image, completes the whole circle.")


@figure("f4-10-exr-dome", size=(WIDE, 2.0), alt=ALT)
def exr_dome(c):
    c.view(-1.6, 1.6, -1.15, 1.2)
    up = [(math.cos(t), math.sin(t)) for t in [math.pi * i / 120 for i in range(121)]]
    c.path(up, color=None, fill=tint("accent", 0.8), closed=True)
    c.arc((0, 0), 1.0, 0, 180, color="ink", width=style.CURVE)
    c.arc((0, 0), 1.0, 180, 360, color="muted", width=style.CTRL, dash="dashed")
    c.path([(-1.35, 0), (1.35, 0)], color="ink", width=style.CURVE * 2)
    r = math.radians(40)
    c.path([(0, 0), (math.cos(r), math.sin(r))], color="ink", width=style.VECTOR)
    c.point((0, 0), color="ink", r=1.4)
    c.label((0.5 * math.cos(r), 0.5 * math.sin(r)), "5.0\\,\\mathrm{m}", pos="above left", size="small", gap=2)
    c.text((-0.45, 0.4), "room", size="small")
    c.text((0, -0.55), "image", size="small", color="muted")
    c.text((1.35, 0), "floor", pos="right", size="small")
