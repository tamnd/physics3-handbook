"""S14, Chapter 6, fig:inr-exr-lamp. The lamp of exr:inr-lamp (LAMP_* of _s14_06c, made up). (a) Two cords from the
ceiling meet at the lamp at a right angle, each at 45 degrees from the vertical (they fall as far as they run across),
with the right angle marked. (b) The forces on the lamp from the point where the cords meet: the weight down and the
pull of each cord along its cord, to scale (the pull of each cord is the weight divided by the square root of 2). No
numbers: the problem asks for them.
"""

import math

from _s14_06c import LAMP_T, LAMP_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.9 / LAMP_W       # units of the drawing for each newton in (b)
Y = 1.0                # the height of the ceiling above the knot in (a)
assert math.isclose(LAMP_T * math.sqrt(2), LAMP_W)

ALT = ("Two panels. (a) A lamp hangs from two cords. The cords are tied to the ceiling at two points and meet above "
       "the lamp, where a mark shows that they make a right angle. (b) A dot for the lamp with three arrows. One "
       "arrow points straight down, marked weight. The other two point up and to the left and up and to the right, "
       "along the cords, each marked pull of the cord, at a right angle to each other.")


def lamp(c, p):
    """A lamp hanging from the point p: a short stem and a shade."""
    x, y = p
    c.path([(x, y), (x, y - 0.12)], color="ink", width=style.CTRL)
    c.path([(x - 0.08, y - 0.12), (x + 0.08, y - 0.12), (x + 0.22, y - 0.36), (x - 0.22, y - 0.36)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!40")


@figure("s14-06-exr-lamp", size=(4.6, 2.0), panels=2, share=True, alt=ALT)
def lamp_fig(a, b):
    ph.ceiling(a, -1.35, 1.35, Y)
    for s in (-1, 1):
        ph.rope(a, [(0.0, 0.0), (s * Y, Y)])
    a.right_angle((0.0, 0.0), (-Y, Y), (Y, Y))
    a.text((-0.5, 0.5), "cord", pos="above left", gap=3)
    a.text((0.5, 0.5), "cord", pos="above right", gap=3)
    lamp(a, (0.0, 0.0))

    b.point((0.0, 0.0), r=2.2)
    w = ph.force(b, (0.0, 0.0), (0.0, -K * LAMP_W), kind="weight")
    b.text(w, "weight", pos="right", gap=4, color="series1")
    d = K * LAMP_T / math.sqrt(2)
    for s in (-1, 1):
        t = ph.force(b, (0.0, 0.0), (s * d, d), kind="tension")
        b.text(t, "pull of the cord", pos="above left" if s < 0 else "above right", gap=2, color="series4")
    b.right_angle((0.0, 0.0), (-d, d), (d, d))
