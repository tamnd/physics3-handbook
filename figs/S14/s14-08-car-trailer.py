"""S14, Chapter 8, fig:trd-car-trailer (ex:trd-trailer). A car of 1200 kg tows a trailer of 400 kg on a level road
(CAR_M, TRL_M, ROAD, CAR_RES, TRL_RES, TR_A and BAR of _s14_08a.py, made up): the push of the road on the driving
wheels 2200 N, the resistance (drag and rolling) 400 N on the car and 200 N on the trailer, a = 1.00 m/s^2, the pull of
the bar on the trailer 600 N. (a) The scene, with the acceleration (thin arrow). (b) to (d) The forces along the road
on three systems, each drawn as a small box, to scale (K inches for each newton): the forward force from the centre,
the backward forces from the back of the box, a little above and below the centre line when there are two. (b) The
car and the trailer: the push of the road, 2200 N, and the two resistances, 400 N and 200 N. (c) The trailer: the
pull of the bar, 600 N, and the resistance, 200 N. (d) The car (with the bar): the push of the road, 2200 N, the
resistance, 400 N, and the pull of the trailer, 600 N. The pull of the bar (c) and the pull of the trailer (d) are an
interaction pair: one stroke each. The forces up and down balance and are not drawn. One canvas in inches.
"""

import numpy as np

from _s14_03a import acc_arrow
from _s14_08a import BAR, CAR_M, CAR_RES, ROAD, TR_A, TRL_M, TRL_RES, car_side, pair_marks, trailer

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 2.0 / ROAD                       # inches for each newton
XD = 2.4                             # the middle of the box of each free-body diagram
BW, BH, DY = 0.24, 0.16, 0.04        # the box, and the offset of two backward arrows
ROWS = (1.85, 1.05, 0.25)            # the middle height of the rows (b), (c), (d)
assert (CAR_M, TRL_M, ROAD, CAR_RES, TRL_RES, BAR) == (1200.0, 400.0, 2200.0, 400.0, 200.0, 600.0)
assert abs(TR_A - 1.0) < 1e-12 and ROAD - CAR_RES - BAR == CAR_M * TR_A

ALT = ("Four parts. (a) A car on a level road tows a box trailer behind it on a short bar. A thin arrow marked a "
       "points forward, to the right, in front of the car. (b) to (d) Three small boxes, each with its forces "
       "along the road. (b) Under the words on the car and the trailer, a long arrow forward, marked push of the "
       "road, 2200 N, and two short arrows backward, marked resistance, 400 N, and resistance, 200 N. (c) Under "
       "the words on the trailer, an arrow forward, marked pull of the bar, 600 N, and a shorter arrow backward, "
       "marked resistance, 200 N. (d) Under the words on the car, a long arrow forward, marked push of the road, "
       "2200 N, and two arrows backward, marked resistance, 400 N, and pull of the trailer, 600 N. The pull of "
       "the bar in (c) and the pull of the trailer in (d) carry one small stroke each.")


def row(c, y, tag, title, fwd, back):
    """One free-body diagram with its middle height at y: the box, the forward force fwd = (newtons, kind, words)
    from its centre, and the backward forces back, a list of (newtons, kind, words, pair) from the back of the box.
    Gives nothing back."""
    m = np.array([XD, y])
    c.text((0.0, y + 0.36), tag, pos="right")
    c.text((XD, y + 0.36), title, pos="center")
    ph.block(c, tuple(m), BW, BH)
    f, kind, words = fwd
    tip = ph.force(c, m, (K * f, 0.0), kind=kind)
    short = K * f < 1.0
    c.text(tuple(tip), words, pos="right" if short else "above left", gap=3, color=ph.FORCES[kind])
    dys = (0.0,) if len(back) == 1 else (DY, -DY)
    for (f, kind, words, pair), dy, pos in zip(back, dys, ("above left", "below left")):
        p = np.array([XD - BW / 2, y + dy])
        tip = ph.force(c, p, (-K * f, 0.0), kind=kind)
        if pair:
            pair_marks(c, p, (-K * f, 0.0))
        c.text(tuple(tip), words, pos="left" if len(back) == 1 else pos, gap=3, color=ph.FORCES[kind])


@figure("s14-08-car-trailer", size=(5.3, 3.3), alt=ALT)
def car_trailer(c):
    y0 = 2.55
    c.text((0.0, y0 + 0.68), "(a)", pos="right")
    ph.ground(c, 0.35, 3.75, y0)
    front = trailer(c, 0.6, y0, w=0.75, h=0.34)
    x0 = front[0] + 0.25
    hook = car_side(c, x0, y0, w=1.2, h=0.45)
    c.path([tuple(front), tuple(hook)], color="ink", width=style.VECTOR)
    c.text((0.6 + 0.375, y0 + 0.18 + 0.17), "trailer", pos="center")
    c.text((x0 + 0.6, y0 + 0.68), "car", pos="center")
    acc_arrow(c, (x0 + 1.4, y0 + 0.3), (x0 + 1.8, y0 + 0.3))
    c.label((x0 + 1.8, y0 + 0.3), r"\mathbf{a}", pos="right", gap=2)

    row(c, ROWS[0], "(b)", "on the car and the trailer", (ROAD, "friction", "push of the road, 2200 N"),
        [(CAR_RES, "drag", "resistance, 400 N", False), (TRL_RES, "drag", "resistance, 200 N", False)])
    row(c, ROWS[1], "(c)", "on the trailer", (BAR, "tension", "pull of the bar, 600 N"),
        [(TRL_RES, "drag", "resistance, 200 N", False)])
    pair_marks(c, (XD, ROWS[1]), (K * BAR, 0.0))
    row(c, ROWS[2], "(d)", "on the car", (ROAD, "friction", "push of the road, 2200 N"),
        [(CAR_RES, "drag", "resistance, 400 N", False), (BAR, "tension", "pull of the trailer, 600 N", True)])
