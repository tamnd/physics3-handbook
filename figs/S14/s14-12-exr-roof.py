"""S14, Chapter 12, fig:spr-exr-roof (exr:spr-roof). A builder stands on a flat roof and holds a rope that runs level
from her hands to a pulley at the edge of the roof, over it, and straight down to a bucket of mortar of 12 kg (RF_M of
_s14_12c.py) that hangs beside the wall. A drawing, not to scale; no forces (the reader draws those on the pulley).
"""

from _s14_12a import bucket
from _s14_12c import RF_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert RF_M == 12.0

ALT = ("A building seen from the side, with a flat roof and a wall on the right. A builder stands on the roof and "
       "holds a rope with her arm forward. The rope runs level from her hand to a pulley on a short post at the edge "
       "of the roof, goes over the top of the pulley, and hangs straight down beside the wall to a bucket marked "
       "12 kg, high above the ground.")

ROOF = 1.6
R = 0.1                  # the radius of the pulley


@figure("s14-12-exr-roof", size=(4.2, 2.6), alt=ALT)
def roof(c):
    ph.ground(c, -2.0, 0.0, ROOF)
    ph.wall(c, 0.0, 0.0, ROOF, side="left")
    ph.ground(c, 0.0, 1.0, 0.0)
    hand = ph.person(c, (-1.2, ROOF), h=0.62, arm=0.0)
    o = (0.22, hand[1] - R)
    c.path([(0.0, ROOF), (0.0, o[1])], color="ink", width=style.CURVE)
    pul = ph.pulley(c, o, r=R, support=(0.0, o[1]))
    hook = (o[0] + R, 0.75)
    ph.rope_over(c, pul, tuple(hand), hook)
    mid, low = bucket(c, hook)
    c.label((hook[0] + 0.16, mid[1]), r"12\,\mathrm{kg}", pos="right", gap=3)
    c.text((-1.0, ROOF - 0.15), "roof", pos="below", gap=3)
    c.text((o[0] + R, o[1] + R), "pulley", pos="above right", gap=3)
    c.view(-2.05, 1.05, -0.2, 2.35)
