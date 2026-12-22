"""S14, Chapter 8, fig:trd-push-box (sec:trd-third-law, why the two forces of a pair do not cancel). A person of 60 kg
pushes a box of 20 kg along a floor (BOX_*, PERSON_M and FEET of _s14_08a.py, made up): the push of the hands 60 N,
the friction of the floor on the box 50 N, a = 0.50 m/s^2 for both; the push of the box on the hands 60 N back and
the forward push of the floor on the feet 90 N. (a) The scene, with the pair at the hands (F_HB a little below F_BH; H for the
hands, B for the box). (b) The forces along the floor on the box, from a dot. (c) The forces along the floor on the
person, from a dot. The arrows of (b) and (c) are to scale (K inches for each newton); the forces up and down
balance and are not drawn.
"""

import numpy as np

from _s14_08a import BOX_FRIC, BOX_PUSH, FEET, PERSON_M, BOX_A, pair_marks

from phb.figlib import figure
from phb.figlib import physics as ph

K = 0.0095
DY = 0.04
assert BOX_PUSH - BOX_FRIC == 10.0 and FEET - BOX_PUSH == PERSON_M * BOX_A == 30.0

ALT = ("Three panels. (a) A stick person on a floor pushes a tall box to the right with both hands. From the "
       "hands an arrow points to the right into the box, marked F H B. A little higher an arrow of the same length "
       "points to the left from the hands, marked F B H. Each has one small stroke across it. (b) Under the words "
       "on the box, a dot with a long arrow to the right, marked push of the hands, and a slightly shorter arrow to "
       "the left, marked friction of the floor. (c) Under the words on the person, a dot with an arrow to the left "
       "as long as the push of the hands, marked push of the box, and a longer arrow to the right, marked push of "
       "the floor.")


@figure("s14-08-push-box", size=(5.3, 1.9), panels=3, ratios=(1.0, 1.05, 1.05), alt=ALT)
def push_box(a, b, c):
    ph.ground(a, -0.4, 1.45, 0.0)
    hand = ph.person(a, (0.0, 0.0), h=1.2, arm=-30.0, lean=0.06)
    side = hand[0] + 0.02
    ph.block(a, (side + 0.3, 0.4), 0.6, 0.8)
    on_box, on_hand = np.array([side, hand[1] - DY]), np.array([hand[0], hand[1] + DY])
    ph.force(a, on_box, (0.3, 0.0), kind="push")
    ph.force(a, on_hand, (-0.3, 0.0), kind="push")
    pair_marks(a, on_box, (0.3, 0.0))
    pair_marks(a, on_hand, (-0.3, 0.0))
    a.label(tuple(on_box + (0.15, 0.0)), r"\mathbf{F}_\text{HB}", pos="below", gap=3)
    a.label(tuple(on_hand - (0.15, 0.0)), r"\mathbf{F}_\text{BH}", pos="above", gap=3)

    m = np.array([0.0, 0.3])
    b.text((0.0, 0.85), "on the box", pos="center")
    ph.force(b, m, (K * BOX_PUSH, 0.0), kind="push")
    ph.force(b, m, (-K * BOX_FRIC, 0.0), kind="friction")
    b.point(m, r=1.8)
    b.text(tuple(m + (K * BOX_PUSH, 0.0)), "push of the hands", pos="above left", gap=3)
    b.text(tuple(m + (-K * BOX_FRIC, 0.0)), "friction of the floor", pos="below right", gap=3, color="series2")

    c.text((0.0, 0.85), "on the person", pos="center")
    ph.force(c, m, (-K * BOX_PUSH, 0.0), kind="push")
    ph.force(c, m, (K * FEET, 0.0), kind="friction")
    c.point(m, r=1.8)
    c.text(tuple(m + (-K * BOX_PUSH, 0.0)), "push of the box", pos="above right", gap=3)
    c.text(tuple(m + (K * FEET, 0.0)), "push of the floor", pos="below left", gap=3, color="series2")
