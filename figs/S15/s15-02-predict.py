"""S15, Chapter 2, fig:wrk-predict (sec:wrk-predict, the prediction). The porter of fig:wrk-opening on the level
platform: a stick person 1.75 m tall carries the bag of 15 kg (PORTER_M of _s15_02a.py), 0.5 m by 0.35 m, by its
handle. The solid arrow is the upward push of the hand on the bag, from the grip; the open arrow is the displacement
of the bag along the platform, 40 m (PORTER_FLAT; not to scale).
"""

from _s15_02a import PORTER_FLAT, PORTER_M
from _s15_02b import open_arrow, porter

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A stick figure walks to the right on a level platform, holding a bag marked 15 kg by its handle in front of "
       "him. A solid arrow points straight up from the handle, marked push. An open arrow points to the right from "
       "the bag along the platform, marked 40 m.")


@figure("s15-02-predict", size=(3.0, 1.9), alt=ALT)
def predict(c):
    ph.ground(c, -0.5, 2.3, 0.0)
    g, box = porter(c, (0.0, 0.0), label=rf"{PORTER_M:.0f}\,\mathrm{{kg}}")
    c.text(tuple(ph.force(c, g, (0.0, 0.8), kind="push")), "push", pos="above", gap=2)
    y = (box[0][1] + box[2][1]) / 2
    open_arrow(c, (box[1][0] + 0.15, y), (box[1][0] + 1.45, y), w=0.05, head=0.2)
    c.label((box[1][0] + 0.8, y - 0.06), rf"{PORTER_FLAT:.0f}\,\mathrm{{m}}", pos="below", gap=3)
