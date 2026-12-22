"""S14, Chapter 8, fig:trd-exr-sleds (exr:trd-sleds, made up: the back sled 12 kg, the front sled 8.0 kg, the pull
60 N; SLED_* of _s14_08c). Two cargo sleds on level snow, each with a crate on it: the back sled on the left, larger,
and the front sled. A short rope ties the crate of the back sled to the crate of the front sled. The front rope goes
level from the top of the front crate to the hand of a girl who walks to the right with the rope in the hand behind
her. The masses are written on the crates, and the pull of the front rope (60 N) is a tension arrow above the rope.
One canvas in inches.
"""

import math

from _s14_08c import SLED_M, SLED_P, crate, kid, sled, snow

from phb.figlib import figure
from phb.figlib import physics as ph

XB, WB = 0.1, 0.9            # the back sled: its back end and its length
XF, WF = 1.45, 0.7           # the front sled
HB, HF = 0.42, 0.34          # the crates on them
DECK = 0.12                  # the top of each deck
TIE = DECK + 0.26            # the height of the front rope
MID = DECK + 0.14            # the height of the rope between the sleds
assert SLED_M == (8.0, 12.0) and SLED_P == 60.0

ALT = ("Two sleds with a crate on each stand in a row on level snow. The crate on the larger back sled, on the left, "
       "is marked 12 kg, and the crate on the front sled is marked 8.0 kg. A short rope ties the two crates. A level "
       "rope goes from the front crate to the hand of a stick girl on the right, who walks to the right. Above this "
       "rope an arrow points to the right, marked 60 N.")


@figure("s14-08-exr-sleds", size=(4.4, 1.3), alt=ALT)
def sleds(c):
    snow(c, 0.0, 3.45, 0.0)
    sled(c, XB, 0.0, w=WB, h=0.07)
    sled(c, XF, 0.0, w=WF, h=0.07)
    b = crate(c, XB + 0.1, DECK, WB - 0.2, HB)
    f = crate(c, XF + 0.08, DECK, WF - 0.16, HF)
    c.text(tuple(b), "12 kg", pos="center")
    c.text(tuple(f), "8.0 kg", pos="center")
    ph.rope(c, [(XB + WB - 0.1, MID), (XF + 0.08, MID)])
    arm = -180.0 + math.degrees(math.asin((0.73 * 0.85 - TIE) / (0.32 * 0.85)))
    hand, _ = kid(c, (3.1, 0.0), h=0.85, facing=1, arm=arm)
    hx = float(hand[0])
    y = TIE
    ph.rope(c, [(XF + WF - 0.08, y), (hx, float(hand[1]))])
    x0 = XF + WF + 0.05
    ph.force(c, (x0, y + 0.12), (0.34, 0.0), kind="tension")
    c.text((x0 + 0.17, y + 0.12), "60 N", pos="above", gap=3, color="series4")
    assert abs(float(hand[1]) - y) < 0.01, hand
