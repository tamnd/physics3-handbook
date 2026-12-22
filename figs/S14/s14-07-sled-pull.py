"""S14, Chapter 7, fig:snd-sled-pull. The sled of ex:snd-sled (SLED_* of _s14_07b: 20 kg, the pull of the rope 60 N
forward, the friction of the snow 20 N back, net 40 N forward, a = 2.0 m/s^2), made-up values. One canvas in inches.

(a) A child walks to the right and pulls the sled behind her with a rope parallel to the ground (the body of the sled
is as high as her hand). (b) The sled as a box with its four forces from its middle: the pull of the rope (forward),
the friction of the snow (back), the weight (down) and the push of the snow (up, equal to the weight). The forces along
the ground are to scale (K in for each newton, so the friction is a third of the pull); the up and down pair is not.
"""

from _s14_07b import SLED_FRIC, SLED_PULL, sled_side

from phb.figlib import figure
from phb.figlib import physics as ph

K = 1.2 / SLED_PULL        # in for each newton along the ground
UP = 0.42
M = (3.45, 0.5)            # the middle of the box in (b)
assert (SLED_PULL, SLED_FRIC) == (60.0, 20.0)

ALT = ("Two drawings. (a) A stick person walks to the right on snow and pulls a sled behind her with a level rope. "
       "(b) The sled as a box with four arrows from its middle: pull of the rope forward, friction of the snow "
       "backward and a third as long, weight down, and push of the snow up, as long as the weight.")


@figure("s14-07-sled-pull", size=(5.3, 1.5), alt=ALT)
def sled_pull(c):
    c.text((-0.1, 1.15), "(a)")
    ph.ground(c, -0.1, 1.75, 0.0)
    hand = ph.person(c, (1.45, 0.0), h=0.95, arm=-125.0, lean=0.08)
    sled_side(c, 0.0, 0.0, w=0.6, h=hand[1] - 0.1)
    ph.rope(c, [(0.6, hand[1] - 0.04), hand])

    c.text((2.05, 1.15), "(b)")
    ph.ground(c, M[0] - 0.4, M[0] + 0.4, M[1] - 0.12)
    ph.block(c, M, 0.3, 0.24)
    tip = ph.force(c, M, (K * SLED_PULL, 0.0), kind="tension")
    c.text(tip - (0.35, 0.0), "pull of the rope", pos="above", gap=3, color="series4")
    tip = ph.force(c, M, (-K * SLED_FRIC, 0.0), kind="friction")
    c.text(tip, "friction of the snow", pos="above left", gap=2, color="series2")
    tip = ph.force(c, M, (0.0, -UP), kind="weight")
    c.text(tip, "weight", pos="right", gap=3, color="series1")
    tip = ph.force(c, M, (0.0, UP), kind="normal")
    c.text(tip, "push of the snow", pos="right", gap=3, color="series3")
    c.point(M, r=1.4)
