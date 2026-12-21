"""A1, Chapter 2, fig:ems-exr-shadow-speed. The shadow of the Moon on the Earth at noon, seen from above the north
pole, not to scale: the Sun on the left, the new Moon between, its umbra falling on the point of the equator where
it is noon. Two arrows there point east: the speed of the shadow (accent) and the speed of the turning ground (ink);
the speed of the shadow over the ground is their difference (@exr:ems-shadow-speed).

The arrows are drawn in the ratio of the numbers of the exercise: the shadow sweeps at 2 pi x 384400 km over one
synodic month of 29.5306 days, 0.947 km/s, and the equator turns at 0.4651 km/s. The program checks the 0.947 km/s.
The figure gives no numbers, since the exercise asks for them. Seen from the north, the Earth turns and the Moon
moves counterclockwise, so at the noon point east is down the page.
"""

import math

import _a1_01 as k1
import _a1_02 as k
from phb.figlib import FILL, figure, style, tint

V_SHADOW = 2 * math.pi * k.D_MOON / (29.5306 * 86400)          # km/s
V_GROUND = 0.4651
assert round(V_SHADOW, 3) == 0.947
SCALE = 1.5 / V_SHADOW                                          # drawing units per km/s
RE, RM, XM = 1.0, 0.25, -3.0                                    # the Earth, the Moon and where the Moon is
XS, YT = -1.25, -0.1                                            # the arrow of the shadow, and where both start

ALT = ("A drawing not to scale, seen from above the north pole of the Earth. The Sun is on the left. The Earth "
       "is a circle with its left half, the day side, lit, and turns counterclockwise. Between them the new Moon "
       "moves counterclockwise on a dashed orbit, lit on the side toward the Sun. Its narrow shadow falls on the "
       "point of the Earth nearest the Sun, where it is noon. There two arrows point down the page, which is "
       "east: a long one for the speed of the shadow and a shorter one, about half as long, for the speed of the "
       "ground. A brace marks the part of the long arrow beyond the short one, the speed of the shadow over the "
       "ground.")


@figure("a1-02-exr-shadow-speed", size=(4.2, 2.2), alt=ALT)
def exr_shadow_speed(c):
    # the Earth: the day side toward the Sun, the night side grey
    c.circle((0, 0), RE, color=None, fill="white")
    c.arc((0, 0), RE, -90, 90, color=None, closed=True, fill=tint("muted", 0.6))
    c.circle((0, 0), RE, color="ink", width=style.VECTOR)
    c.point((0, 0), r=1.4)
    c.text((0, 0), "north pole", pos="above", gap=3, size="footnotesize")
    c.arc((0, 0), 0.42, 200, 320, color="ink", width=0.5, arrow="->")
    c.text((0.75, 0.75), "Earth", pos="above right", gap=2)
    # the Sun and the Moon
    k1.sun(c, (-4.55, 0.0), r=0.2, ray=0.1)
    c.text((-4.55, -0.42), "Sun", pos="below", gap=1)
    c.arc((0, 0), -XM, 162, 200, color="muted", width=style.CONSTR, dash="dashed", arrow="->")
    c.circle((XM, 0), RM, color=None, fill=tint("muted", 0.5))
    c.arc((XM, 0), RM, 90, 270, color=None, closed=True, fill="white")
    c.circle((XM, 0), RM, color="ink", width=style.VECTOR)
    c.text((XM, RM), "Moon", pos="above", gap=3)
    # the umbra, from the edge of the Moon to the ground
    c.path([(XM, RM), (-RE, 0.04), (-RE, -0.04), (XM, -RM)], color=None, closed=True, fill=tint("ink", 0.35),
           layer=FILL)
    # the two speeds, east at the noon point
    ls, lg = SCALE * V_SHADOW, SCALE * V_GROUND
    c.arrow((XS, YT), (XS, YT - ls), color="accent", width=1.0)
    c.arrow((-RE, YT), (-RE, YT - lg), color="ink", width=1.0)
    c.text((XS, YT - ls), "shadow", pos="left", gap=3, color="accent")
    c.text((-RE, YT - lg), "ground", pos="right", gap=3, halo=True)
    c.path([(-RE, YT - lg), (XS, YT - lg)], color="muted", width=style.CONSTR, dash="dotted")
    c.brace((XS - 0.07, YT - ls), (XS - 0.07, YT - lg), "difference", math=False)
    c.arrow((-0.55, -1.05), (-0.55, -1.5), color="muted", width=style.CONSTR)
    c.text((-0.55, -1.3), "east", pos="right", gap=3, color="mutedtext")
    k1.not_to_scale(c, (0.9, -1.45), pos="center")
    assert abs(ls / lg - V_SHADOW / V_GROUND) < 1e-12
