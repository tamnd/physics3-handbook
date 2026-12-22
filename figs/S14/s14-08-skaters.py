"""S14, Chapter 8, fig:trd-skaters (sec:trd-interactions). Two skaters on smooth ice, A large and B small, stand at
rest with their hands together. (a) A pushes on B: the push of A on B acts on the hand of B (to the right), the push
of B on A acts on the hand of A (to the left). The two arrows have the same length and the same mark; they are drawn
a little above and below each other so that both can be seen. (b) A moment later both skaters slide apart; the open
arrows are their velocities, the one of the smaller skater longer. No values: the lengths of (b) show only that the
smaller skater moves faster (sec:trd-third-law explains it with the second law).
"""

import math

from _s14_02a import open_arrow
from _s14_08a import pair_marks, skates, stick

from phb.figlib import figure
from phb.figlib import physics as ph

HA, HB = 1.25, 0.95          # the heights of the two skaters (A larger)
ARM_A = -50.0
F = 0.26                     # the length of each arrow of the pair
DY = 0.06                    # the two arrows sit this far above and below the hands

ALT = ("Two panels. (a) Two stick people on skates stand on ice and face each other, a tall one on the left marked A "
       "and a short one on the right marked B. Their hands touch. At the hands an arrow points to the right, marked "
       "F AB, and an arrow of the same length points to the left, marked F BA. Each arrow has one small stroke "
       "across it. (b) The same two skaters farther apart, with their arms down. An open arrow over A points to the "
       "left, and a longer open arrow over B points to the right.")


def pair_of_skaters(c, xa):
    """Skater A with feet at xa facing right and skater B facing left, with their hands together. Gives back the
    point where the hands meet."""
    hand = stick(c, (xa, 0.0), h=HA, facing=1, arm=ARM_A)
    skates(c, (xa, 0.0), h=HA)
    yb = hand[1] - 0.73 * HB                       # the shoulder of B is at 0.73 HB above the ice
    a = math.degrees(math.asin(yb / (0.32 * HB)))
    xb = hand[0] + 0.03 * HB + 0.32 * HB * math.cos(math.radians(a))
    stick(c, (xb, 0.0), h=HB, facing=-1, arm=a)
    skates(c, (xb, 0.0), h=HB)
    return hand, xb


@figure("s14-08-skaters", size=(5.3, 1.9), panels=2, alt=ALT)
def skaters(a, b):
    ph.ground(a, -0.4, 1.55, -0.04)
    hand, xb = pair_of_skaters(a, 0.3)
    p_on_b, p_on_a = hand + (0.0, DY), hand - (0.0, DY)
    ph.force(a, p_on_b, (F, 0.0))
    ph.force(a, p_on_a, (-F, 0.0))
    pair_marks(a, p_on_b, (F, 0.0))
    pair_marks(a, p_on_a, (-F, 0.0))
    a.label(tuple(p_on_b + (F / 2, 0.0)), r"\mathbf{F}_\text{AB}", pos="above", gap=2)
    a.label(tuple(p_on_a - (F / 2, 0.0)), r"\mathbf{F}_\text{BA}", pos="below", gap=2)
    a.label((0.3, -0.04), "A", pos="below", gap=4)
    a.label((xb, -0.04), "B", pos="below", gap=4)

    ph.ground(b, -0.4, 1.95, -0.04)
    for x, h, s in ((0.0, HA, 1), (1.55, HB, -1)):
        stick(b, (x, 0.0), h=h, facing=s, arm=-75.0)
        skates(b, (x, 0.0), h=h)
    open_arrow(b, (0.15, HA + 0.12), (-0.25, HA + 0.12), color="ink", w=0.03, head=0.11)
    open_arrow(b, (1.45, HB + 0.12), (2.05, HB + 0.12), color="ink", w=0.03, head=0.11)
    b.label((0.0, -0.04), "A", pos="below", gap=4)
    b.label((1.55, -0.04), "B", pos="below", gap=4)
