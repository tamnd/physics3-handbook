"""S14, Chapter 7, fig:snd-car. The car of ex:snd-car (CAR_* of _s14_07b: 1300 kg, forward push of the road 1750 N,
drag of the air 320 N, rolling resistance 130 N, net 1300 N forward, a = 1.00 m/s^2), made-up values. One canvas in
inches.

(a) The car on the road with its velocity (open arrow, 100 km/h) and its acceleration (thin arrow). (b) The car as a
box with its forces. Along the road the arrows are to scale (K in for each newton): the forward push from the
centre, the two backward forces from the back of the box (so that they show), a little above and below the centre
line. The weight and the push of the road up are equal and not to scale. (c) The three forces along the road head
to tail, on rows one below the other, and the net force (thick ink arrow) from the first tail to the last head, at
the same scale.
"""

from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_05a import car_side
from _s14_07b import CAR_DRAG, CAR_FWD, CAR_NET, CAR_ROLL

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.0 / CAR_FWD          # in for each newton along the road
UP = 0.45                  # the length of the up and down arrows (not to scale)
DY = 0.05
MB = (2.6, 0.45)           # the centre of the box in (b)
X0 = 3.95                  # the first tail in (c)
assert (CAR_FWD, CAR_DRAG, CAR_ROLL, CAR_NET) == (1750.0, 320.0, 130.0, 1300.0)

ALT = ("Three drawings. (a) A car on a level road, seen from the side, with an open arrow pointing forward, marked "
       "100 km/h, and a thin arrow forward marked a. (b) The car as a box with five arrows. A long arrow from "
       "its centre marked forward push points forward. Two short arrows from the back of the box point "
       "backward: drag of the air, about a fifth of the forward push, and rolling resistance, shorter still. "
       "An arrow marked push of the road points up, and an arrow of the same length marked weight points down. "
       "(c) The forward push, then the drag and the rolling resistance back from its head, on rows one below the "
       "other, and a thick arrow below them from the first tail to the last head, marked F net = 1300 N.")


@figure("s14-07-car", size=(5.3, 1.8), alt=ALT)
def car(c):
    c.text((-0.05, 1.15), "(a)")
    ph.ground(c, -0.05, 1.2, y=0.15)
    car_side(c, 0.05, 0.26, w=1.1, h=0.42, color="muted!35")
    open_arrow(c, (0.2, 0.9), (0.9, 0.9), color="ink", w=0.035, head=0.13)
    c.label((0.9, 0.9), r"100\ \mathrm{km/h}", pos="right", gap=2)
    acc_arrow(c, (0.2, -0.15), (0.7, -0.15))
    c.label((0.7, -0.15), "a", pos="right", gap=2)

    c.text((1.45, 1.15), "(b)")
    ph.block(c, MB, w=0.3, h=0.18, fill="muted")
    fw = ph.force(c, MB, (K * CAR_FWD, 0.0), kind="push")
    dr = ph.force(c, (MB[0] - 0.15, MB[1] + DY), (-K * CAR_DRAG, 0.0), kind="drag")
    ro = ph.force(c, (MB[0] - 0.15, MB[1] - DY), (-K * CAR_ROLL, 0.0), kind="friction")
    up = ph.force(c, MB, (0.0, UP), kind="normal")
    dn = ph.force(c, MB, (0.0, -UP), kind="weight")
    c.text(fw - (0.3, 0.0), "forward push", pos="below", gap=3)
    c.text(dr, "drag of the air", pos="above left", gap=1, color="series5")
    c.text(ro, "rolling resistance", pos="below left", gap=1, color="series2")
    c.text(up, "push of the road", pos="right", gap=3, color="series3")
    c.text(dn, "weight", pos="right", gap=3, color="series1")

    c.text((X0 - 0.1, 1.15), "(c)")
    ys = (0.75, 0.6, 0.45)
    x = X0
    for k, (f, kind) in enumerate(((CAR_FWD, "push"), (-CAR_DRAG, "drag"), (-CAR_ROLL, "friction"))):
        if k:
            c.path([(x, ys[k - 1]), (x, ys[k])], color="muted", width=style.CONSTR, dash="dotted")
        ph.force(c, (x, ys[k]), (K * f, 0.0), kind=kind)
        x += K * f
    c.path([(x, ys[-1]), (x, 0.25)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(X0, 0.9), (X0, 0.15)], color="muted", width=style.CONSTR)
    c.arrow((X0, 0.25), (X0 + K * CAR_NET, 0.25), color="ink", width=1.8)
    c.label((X0 + K * CAR_NET / 2, 0.22), r"F_\text{net} = 1300\,\mathrm{N}", pos="below", gap=3)
