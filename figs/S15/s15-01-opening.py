"""S15, Chapter 1, fig:fan-opening (index.md). A child walks to the right on level snow and pulls a friend on a sledge
by a rope at 30 degrees above the snow (PULL_T of _s15_01a.py). The pull of the rope acts at the front of the sledge,
along the rope; its forward and upward components are dashed, with the 30 degree arc. A sketch: the arrow shows the
direction of the pull, and its length is not to a scale.
"""

import math

import numpy as np

from _s15_01a import PULL_T, parts, sitter, sledge, unit

from phb.figlib import figure
from phb.figlib import physics as ph

H, ARM, LEAN = 1.4, 230.0, 0.06     # the child: height, angle of the front arm, lean of the head
FLEN = 0.95                                    # length of the pull arrow, in units of the drawing

ALT = ("A sledge on level snow, seen from the side, with a friend sitting on it. In front, a child walks to the "
       "right and holds a rope in a hand that hangs behind, at the height of the hips. The rope rises from the "
       "front of the sledge to the hand of the child at an angle marked 30 degrees above the snow. A solid arrow "
       "along the rope from the front of the sledge is marked pull. Two dashed arrows start at the same point: one "
       "along the snow, marked forward, and one straight up, marked upward. Dotted lines join their tips to the tip "
       "of the pull.")


@figure("s15-01-opening", size=(5.0, 2.3), alt=ALT)
def opening(c):
    tie = sledge(c, 0.0, 0.0)
    sitter(c, 0.22, 0.19, s=1.0)
    # ph.person with the feet at (x, 0) has the shoulder at (x + LEAN, 0.73 H) and the hand 0.32 H from it along ARM
    hand_y = 0.73 * H + 0.32 * H * math.sin(math.radians(ARM))
    hand_x = tie[0] + (hand_y - tie[1]) / math.tan(math.radians(PULL_T))
    x = hand_x - LEAN - 0.32 * H * math.cos(math.radians(ARM))
    hand = ph.person(c, (x, 0.0), h=H, arm=ARM, lean=LEAN)
    assert abs(math.degrees(math.atan2(hand[1] - tie[1], hand[0] - tie[0])) - PULL_T) < 1e-9
    assert FLEN < math.hypot(*(hand - tie))
    ph.rope(c, [tuple(tie), tuple(hand)])
    ph.ground(c, -0.25, x + 0.45, 0.0)
    v = FLEN * unit(PULL_T)
    tip = ph.force(c, tie, v, kind="tension")
    t1, t2 = parts(c, tie, v, color="series4")
    c.text(tuple(tip), "pull", pos="above left", gap=3)
    c.text((tie[0] + 0.72 * (t1[0] - tie[0]), tie[1]), "forward", pos="above", gap=3)
    c.text(tuple(t2), "upward", pos="left", gap=4)
    c.angle(tuple(tie), tuple(t1), tuple(tip), r"30^\circ", r=20)
