"""S15, Chapter 2, fig:wrk-ex-lift (ex:wrk-lift). The bag of 12 kg (LIFT_M of _s15_02a.py) lifted at a steady speed
from the floor onto a table 0.80 m high (LIFT_H), drawn in metres: the bag (0.4 m by 0.3 m) dashed on the floor
where it started and solid at the height of the table top, beside the table. The solid arrow from the grip is the
push of the hands, F = m g (117.72 N, LIFT_F; not to scale); the open arrow, from the middle of the first place to
the middle of the last, is the displacement of 0.80 m, straight up.
"""

from _s15_02a import LIFT_H, LIFT_M
from _s15_02b import bag, open_arrow, table

from phb.figlib import figure
from phb.figlib import physics as ph

BW, BH, X = 0.4, 0.3, 0.25     # the bag and the x of its middle (m)

ALT = ("A table stands on the floor at the right. At the left a dashed outline of a bag sits on the floor, and "
       "straight above it the bag, marked 12 kg, is held level with the table top. A solid arrow points up from "
       "its handle, marked F equals m g. At the left an open arrow points straight up, from the middle of the "
       "dashed bag to the middle of the bag, marked 0.80 m.")


@figure("s15-02-ex-lift", size=(3.0, 2.2), alt=ALT)
def ex_lift(c):
    ph.ground(c, -0.45, 1.55, 0.0)
    table(c, 0.62, 1.45, LIFT_H)
    bag(c, (X, BH / 2), BW, BH, dashed=True)
    g, _ = bag(c, (X, LIFT_H + BH / 2), BW, BH, label=rf"{LIFT_M:.0f}\,\mathrm{{kg}}")
    c.label(tuple(ph.force(c, g, (0.0, 0.5), kind="push")), "F = m g", pos="above", gap=2)
    open_arrow(c, (-0.12, BH / 2), (-0.12, LIFT_H + BH / 2), w=0.03, head=0.11)
    c.label((-0.15, BH / 2 + LIFT_H / 2), rf"{LIFT_H:.2f}\,\mathrm{{m}}", pos="left", gap=2)
