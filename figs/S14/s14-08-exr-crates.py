"""S14, Chapter 8, fig:trd-exr-crates (exr:trd-crates, made up: 4.0, 6.0 and 10 kg, a push of 40 N; CRATES_* of
_s14_08c). A worker on the left leans forward and pushes crate 1 to the right with both arms, drawn as one; crates
2 and 3 stand in a row against it on a smooth floor. The sides of the crates grow with the mass. A short push arrow
under the arm, marked 40 N below it. The numbers of the crates are inside them and their masses above them. One canvas in inches.
"""

import math

from _s14_08c import CRATES_M, CRATES_PUSH, crate, kid

from phb.figlib import figure
from phb.figlib import physics as ph

SIDES = (0.62, 0.7, 0.84)    # the sides of crates 1, 2 and 3
X1 = 0.95                    # the left side of crate 1
HW = 0.9                     # the height of the worker
ARM = -25.0                  # the angle of the arm, degrees
LEAN = 0.2
assert CRATES_M == (4.0, 6.0, 10.0) and CRATES_PUSH == 40.0

ALT = ("A stick worker on the left leans forward and pushes a row of three crates to the right along a floor. The "
       "crates grow from left to right: crate 1 is marked 4.0 kg, crate 2 is marked 6.0 kg and crate 3 is marked "
       "10 kg. Under the arm of the worker a short arrow points to the right, marked 40 N.")


@figure("s14-08-exr-crates", size=(3.7, 1.35), alt=ALT)
def crates(c):
    ph.ground(c, -0.05, X1 + sum(SIDES) + 0.15, 0.0)
    x = X1
    for k, (s, m) in enumerate(zip(SIDES, ("4.0 kg", "6.0 kg", "10 kg"))):
        mid = crate(c, x, 0.0, s, s)
        c.text(tuple(mid), str(k + 1), pos="center")
        c.text((float(mid[0]), s), m, pos="above", gap=4)
        x += s
    # the worker: the hand touches the left side of crate 1, below its top
    reach = 0.32 * HW * math.cos(math.radians(ARM))
    hand, _ = kid(c, (X1 - reach - LEAN, 0.0), h=HW, facing=1, arm=ARM, lean=LEAN, back=False)
    hy = float(hand[1])
    assert abs(float(hand[0]) - X1) < 1e-9 and hy < SIDES[0] - 0.05
    ay = hy - 0.1
    tip = ph.force(c, (X1 - 0.3, ay), (0.28, 0.0), kind="push")
    c.text((X1 - 0.16, ay), "40 N", pos="below", gap=3)
    assert abs(float(tip[0]) - (X1 - 0.02)) < 1e-9
