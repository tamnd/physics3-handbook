"""S14, Chapter 8, fig:trd-scales-setup (lab:trd-two-scales). The set-up of the lab, seen from the side, not to scale.
(a) The first run: a string ties the ring of scale B to the handle of a shut door; scale A hooks into scale B, and a
person (height 1.7 in the units of the drawing) pulls the ring of A. (b) The second run: a friend holds the ring of B
and the person holds the ring of A. In both panels a phone stands on a chair and films the two dials. No values.
"""

import math

from _s14_08a import stick
from _s14_08b import spring_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two side views. (a) On the left, a shut door seen edge on, with a handle. A string ties scale B to the "
       "handle; the hook of scale A is hooked into the hook of scale B, and a stick person on the right, marked "
       "you, holds the ring of scale A. (b) A stick person on the left, marked friend, holds the ring of scale B; "
       "the hook of B is hooked into the hook of scale A, and the stick person on the right, marked you, holds the "
       "ring of A. In both views a phone stands on a chair under the scales.")

H = 1.7          # the height of a person
ARM = -35.0      # the angle of the front arm
LS = 0.45        # the length of a scale from its ring to its hook (larger than life)
GAP = 0.03       # the hooks of the two scales hook into each other


def you(c, hand_x):
    """The person on the right, facing left, whose front hand is at x = hand_x. Gives back the hand."""
    x = hand_x + 0.03 * H + 0.32 * H * math.cos(math.radians(ARM))      # the feet, from the geometry of stick()
    hand = stick(c, (x, 0.0), h=H, facing=-1, arm=ARM)
    c.text((x, H + 0.02), "you", pos="above", gap=3)
    return hand


def pair(c, x_ring_b, y):
    """Scale B (ring on the left at x_ring_b) hooked into scale A (ring on the right). Gives back the ring of A."""
    qb = (x_ring_b + LS, y)
    spring_scale(c, (x_ring_b, y), qb)
    pa = (x_ring_b + 2 * LS + GAP, y)
    spring_scale(c, pa, (x_ring_b + LS + GAP, y))
    c.text((x_ring_b + 0.55 * LS, y + 0.06), "B", pos="above", gap=3)
    c.text((x_ring_b + LS + GAP + 0.45 * LS, y + 0.06), "A", pos="above", gap=3)
    return pa


def chair_phone(c, x0):
    """A chair seen from the side with its seat from x0 to x0 + 0.3, and a phone that stands on it."""
    seat = 0.42
    c.path([(x0, seat), (x0 + 0.3, seat)], color="ink", width=style.VECTOR)
    for x in (x0 + 0.02, x0 + 0.28):
        c.path([(x, seat), (x, 0.0)], color="ink", width=style.CTRL)
    c.path([(x0 + 0.3, seat), (x0 + 0.3, seat + 0.3)], color="ink", width=style.CTRL)
    c.rounded_rect(x0 + 0.09, seat, x0 + 0.17, seat + 0.16, 0.015, color="ink", width=style.CTRL, fill="muted!40")
    c.circle((x0 + 0.13, seat + 0.13), 0.012, color="ink", width=style.CTRL, fill="white")
    c.text((x0 + 0.09, seat + 0.08), "phone", pos="left", gap=3)


@figure("s14-08-scales-setup", panels=2, size=(5.3, 2.5), share=True, alt=ALT)
def scales_setup(a, b):
    # (a) the first run: the door holds scale B
    ph.ground(a, -0.2, 2.1, 0.0)
    y = 0.73 * H + 0.32 * H * math.sin(math.radians(ARM))                 # the height of the front hand
    a.rounded_rect(-0.07, 0.0, 0.0, 2.0, 0.01, color="ink", width=style.VECTOR, fill="muted!25")
    a.text((-0.035, 2.0), "door", pos="above", gap=3)
    a.path([(0.0, y), (0.07, y)], color="ink", width=style.VECTOR)              # the handle
    a.path([(0.07, y), (0.13, y)], color="ink", width=style.CTRL)               # the string
    pa = pair(a, 0.13, y)
    you(a, pa[0])
    chair_phone(a, 0.45)
    # (b) the second run: a friend holds scale B
    ph.ground(b, -0.35, 2.15, 0.0)
    fh = stick(b, (-0.05, 0.0), h=H, facing=1, arm=ARM)
    b.text((-0.05, H + 0.02), "friend", pos="above", gap=3)
    pa = pair(b, float(fh[0]), float(fh[1]))
    you(b, pa[0])
    chair_phone(b, 0.75)
