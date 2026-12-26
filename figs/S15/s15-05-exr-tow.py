"""S15, Chapter 5, fig:pwr-exr-tow (exr:pwr-tow). A skier of 70 kg on a slope at 15 deg, pulled up it at a steady
2.5 m/s by a rope tow (TO_* of _s15_05c.py), not to scale. The pull of the rope, 250 N, is an arrow from her hand at
20 deg above the slope, with a dashed line along the slope to mark the angle; the rope runs on beyond the tip of the
arrow. An open arrow parallel to the slope, behind her, marks her velocity.
"""

import math

from _s15_03a import open_arrow
from _s15_05c import TO_F, TO_M, TO_SL, TO_TH, TO_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TO_M, TO_SL, TO_F, TO_TH, TO_V) == (70.0, 15.0, 250.0, 20.0, 2.5)
BASE = 4.0                     # the base of the slope as drawn
S0 = 2.2                       # where the skier stands, along the slope from the foot
H = 0.95                       # her height as drawn
LF = 0.8                       # the length of the arrow of the pull
ROPE = TO_SL + TO_TH           # the rope, in degrees above the level
ARC = 60                       # the radius of the arc of the 15 deg at the foot, in points
ANG15 = (1.2, 0.13)            # the 15 deg, right of the arc, inside the wedge and clear of its sides

ALT = ("A skier stands on a slope that rises to the right at 15 degrees. She holds a rope that runs up and to the "
       "right. An arrow from her hand along the rope is marked 250 N. A dashed line from her hand runs along the "
       "slope, and the angle between it and the rope is marked 20 degrees. Behind her, an open arrow parallel to "
       "the slope points up it, marked v = 2.5 m/s. A label beside her reads m = 70 kg.")


@figure("s15-05-exr-tow", size=(4.2, 1.9), alt=ALT)
def tow(c):
    s = ph.incline(c, foot=(0.0, 0.0), base=BASE, angle=TO_SL, label=None)
    c.angle((0.0, 0.0), (BASE, 0.0), s.at(1.0, 0.0), None, r=ARC)
    c.label(ANG15, r"15^\circ", pos="right", gap=1)
    c.path([s.at(S0 - 0.32, 0.03), s.at(S0 + 0.32, 0.03)], color="ink", width=style.VECTOR)
    feet = s.at(S0, 0.03)
    hand = ph.person(c, feet, h=H, arm=ROPE)
    u = (math.cos(math.radians(TO_SL)), math.sin(math.radians(TO_SL)))
    r = (math.cos(math.radians(ROPE)), math.sin(math.radians(ROPE)))
    far = (hand[0] + 1.35 * r[0], hand[1] + 1.35 * r[1])
    ph.rope(c, [hand, far], width=style.CTRL)
    tip = ph.force(c, hand, (LF * r[0], LF * r[1]), kind="tension")
    c.label(tip, r"250\,\mathrm{N}", pos="above left", gap=4, color="series4")
    c.path([hand, (hand[0] + 0.75 * u[0], hand[1] + 0.75 * u[1])], color="muted", width=style.CONSTR,
           dash="dashed")
    c.angle(hand, (hand[0] + u[0], hand[1] + u[1]), (hand[0] + r[0], hand[1] + r[1]), r"20^\circ", r=26)
    a, b = s.at(0.45, 0.75), s.at(1.25, 0.75)
    open_arrow(c, a, b)
    c.label(s.at(0.85, 0.85), r"v = 2.5\,\mathrm{m/s}", pos="above left")
    c.label(s.at(S0 - 0.35, 0.25), r"m = 70\,\mathrm{kg}", pos="left")
