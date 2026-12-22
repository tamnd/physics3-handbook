"""S14, Chapter 8, fig:trd-exr-crates (exr:trd-crates, made up: 4.0, 6.0 and 10 kg, a push of 40 N; CRATES_* of
_s14_08c). A worker on the left pushes crate 1 to the right with a level arm; crates 2 and 3 stand in a row against
it on a smooth floor. The sides of the crates grow with the mass. A short push arrow above the hand, marked 40 N. The
numbers of the crates are inside them and their masses above them. One canvas in inches.
"""

from _s14_08c import CRATES_M, CRATES_PUSH, crate, kid

from phb.figlib import figure
from phb.figlib import physics as ph

SIDES = (0.42, 0.5, 0.66)    # the sides of crates 1, 2 and 3
X1 = 0.95                    # the left side of crate 1
HW = 1.15                    # the height of the worker
assert CRATES_M == (4.0, 6.0, 10.0) and CRATES_PUSH == 40.0

ALT = ("A stick worker on the left pushes a row of three crates to the right along a floor. The crates grow from "
       "left to right: crate 1 is marked 4.0 kg, crate 2 is marked 6.0 kg and crate 3 is marked 10 kg. Above the "
       "hand of the worker a short arrow points to the right, marked 40 N.")


@figure("s14-08-exr-crates", size=(3.7, 1.35), alt=ALT)
def crates(c):
    ph.ground(c, -0.05, X1 + sum(SIDES) + 0.15, 0.0)
    x = X1
    for k, (s, m) in enumerate(zip(SIDES, ("4.0 kg", "6.0 kg", "10 kg"))):
        mid = crate(c, x, 0.0, s, s)
        c.text(tuple(mid), str(k + 1), pos="center")
        c.text((float(mid[0]), s), m, pos="above", gap=4)
        x += s
    # the worker: the arm is level, and the hand touches crate 1
    reach = 0.32 * HW
    lean = 0.12
    hand, _ = kid(c, (X1 - reach - lean, 0.0), h=HW, facing=1, arm=0.0, lean=lean)
    hy = float(hand[1])
    tip = ph.force(c, (X1 - 0.34, hy + 0.12), (0.3, 0.0), kind="push")
    c.text((X1 - 0.19, hy + 0.12), "40 N", pos="above", gap=3)
    assert abs(float(tip[0]) - (X1 - 0.04)) < 1e-9
