"""E3, Chapter 9, fig:fpi-exr-wedge. A glass plate whose faces are not parallel, slid sideways in its own plane.

Seen from the side. The front face of the plate is upright; the back face leans, so that the plate is thicker at
the top than at the bottom. The angle between the faces is drawn at about 11 degrees, far too large: in
exr:fpi-lab-wedge it is about 26 microradians. A cone of light from the focus on the left meets the plate; d is the
thickness where the axis of the cone meets it. A double arrow beside the plate marks the sideways move in its own
plane (up and down in the drawing), which brings thicker or thinner glass into the light.
"""

import math

from _e3_09b import W
from phb.figlib import figure, style

XF = 0.0                    # the focus
XP, HP = 2.6, 1.15          # the front face of the plate, half its height
T_BOT, T_TOP = 0.12, 0.58   # the thickness at the bottom and at the top
HCONE = 0.42                # half the height of the cone at the plate


def back(y):
    """The x of the back face at the height y."""
    return XP + T_BOT + (T_TOP - T_BOT) * (y + HP) / (2 * HP)


D0 = back(0.0) - XP
assert abs(D0 - 0.5 * (T_BOT + T_TOP)) < 1e-12
assert round(math.degrees(math.atan((T_TOP - T_BOT) / (2 * HP)))) == 11

ALT = ("A sketch from the side. A cone of light from a focus on the left meets an upright glass plate whose faces "
       "are not parallel, with the angle drawn far too large: the plate is thicker at the top and thinner at the "
       "bottom. The thickness d is marked where the light meets it. A double arrow beside the plate shows the "
       "plate sliding up and down in its own plane.")


@figure("e3-09-exr-wedge", size=(W(0.75), 2.1), alt=ALT)
def exr_wedge(c):
    c.polygon([(XF, 0.0), (XP, HCONE), (XP, -HCONE)], fill="accent!15", color=None)
    for s in (1, -1):
        c.segment((XF, 0.0), (XP, s * HCONE), color="accent", width=style.CTRL)
    c.segment((XF, 0.0), (XP, 0.0), color="muted", width=style.CTRL, dash="dash dot")
    c.point((XF, 0.0), color="accent", r=1.8)
    c.text((XF, 0.0), "focus", pos="left", gap=3)
    c.region([(XP, -HP), (back(-HP), -HP), (back(HP), HP), (XP, HP)], color="muted", k=0.75, edge="ink",
             width=style.CTRL)
    c.segment((XP, 0.0), (XP + D0, 0.0), color="ink", width=style.CONSTR, arrow="<->")
    c.label((XP + D0, 0.0), "d", pos="right", gap=2)
    c.text((XP + 0.5 * T_TOP, HP), "thicker", pos="above", gap=3)
    c.text((XP + 0.5 * T_BOT, -HP), "thinner", pos="below", gap=3)
    xa = back(HP) + 0.3
    c.segment((xa, -0.8), (xa, 0.8), color="ink", width=style.VECTOR, arrow="<->")
    c.text((xa, 0.0), "slide", pos="right", gap=3)
