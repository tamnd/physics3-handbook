"""S15, Chapter 2, fig:wrk-opening (the opening). A porter carries a bag of 15 kg (PORTER_M of _s15_02a.py) at a
steady pace: (a) along a level platform 40 m long (PORTER_FLAT), (b) up a flight of stairs that rises 6.0 m over a
run of 9.0 m (PORTER_RISE, PORTER_RUN), drawn in metres with 16 steps. The porter is 1.75 m tall and the bag
0.5 m by 0.35 m. In each part the solid arrow is the upward push of the hand on the bag, from the grip, and the open
arrow the displacement of the bag (not to scale: the platform is 40 m long).
"""

import math

from _s15_02a import PORTER_FLAT, PORTER_M, PORTER_RISE, PORTER_RUN
from _s15_02b import open_arrow, porter, stairs, unit

from phb.figlib import figure
from phb.figlib import physics as ph

N = 16                                              # the steps drawn
SLOPE = math.degrees(math.atan2(PORTER_RISE, PORTER_RUN))

ALT = ("Two panels. (a) A stick figure walks to the right on a level platform, holding a bag marked 15 kg by its "
       "handle in front of him. A solid arrow points straight up from the handle, marked push. An open arrow points "
       "to the right from the bag along the platform, marked 40 m. (b) The same porter with the bag stands on the "
       "lower steps of a flight of stairs that rises to the right. A solid arrow points straight up from the handle, "
       "marked push. An open arrow points up the stairs, parallel to them. A double arrow at the right of the stairs, "
       "from the floor to the top step, is marked 6.0 m.")


@figure("s15-02-opening", size=(5.1, 2.2), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def opening(a, b):
    a.caption = "platform"
    ph.ground(a, -0.5, 2.3, 0.0)
    g, box = porter(a, (0.0, 0.0), label=rf"{PORTER_M:.0f}\,\mathrm{{kg}}")
    a.text(tuple(ph.force(a, g, (0.0, 0.8), kind="push")), "push", pos="above", gap=2)
    y = (box[0][1] + box[2][1]) / 2
    open_arrow(a, (box[1][0] + 0.15, y), (box[1][0] + 1.45, y), w=0.05, head=0.2)
    a.label((box[1][0] + 0.8, y - 0.06), rf"{PORTER_FLAT:.0f}\,\mathrm{{m}}", pos="below", gap=3)

    b.caption = "stairs"
    noses = stairs(b, 0.0, 0.0, PORTER_RUN, PORTER_RISE, N)
    ph.ground(b, -0.6, PORTER_RUN + 1.6, 0.0, depth=0.35, gap=0.4)
    dx = PORTER_RUN / N
    x = noses[3][0] + 0.2 * dx
    g, box = porter(b, (x, noses[3][1]), stride=0.05)
    b.text(tuple(ph.force(b, g, (0.0, 1.6), kind="push")), "push", pos="above", gap=2)
    p = box[2] + (0.35, 0.25)
    open_arrow(b, tuple(p), tuple(p + 4.6 * unit(SLOPE)), w=0.09, head=0.4)
    ph.dimension(b, (PORTER_RUN, 0.0), (PORTER_RUN, PORTER_RISE), rf"{PORTER_RISE:.1f}\,\mathrm{{m}}", offset=-0.6)
