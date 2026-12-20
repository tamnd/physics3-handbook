"""M1, Chapter 2, fig:galilean-frames.

A passenger in a train that moves at v0 = 3.0 m/s drops a ball from rest at the height h = 1.25 m. The dots give the
ball every 0.1 s. (a) In the frame of the train the ball falls straight down. (b) In the frame of the ground it moves
on the parabola x = v0 t, y = h - g t^2/2, and the train (drawn at the start, grey, and at the landing) moves with
it: the ball lands under the hand in both frames, after sqrt(2h/g) = 0.50 s. The moving figure lets the reader set v0;
this static state is the printed one.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ball  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

V0, H, DT = 3.0, 1.25, 0.1
TF = math.sqrt(2 * H / G)
assert abs(TF - 0.505) < 1e-3 and abs(V0 * TF - 1.514) < 1e-3
PH = H / 0.73              # a person whose hand, held straight forward, is at the height H
R = 0.05
TS = [k * DT for k in range(int(TF / DT) + 1)] + [TF]

ALT = ("Two panels at one scale. Left, in the frame of the train: a person in a coach holds out a hand, and the dots "
       "of the dropped ball fall in a straight vertical line to the floor under the hand. Right, in the frame of the "
       "ground: the coach moves to the right at 3.0 m/s, drawn grey where it starts and black where the ball lands. "
       "The dots of the ball lie on a parabola that ends on the floor under the hand of the person in the black "
       "coach.")


def coach(c, x0: float, color: str = "ink"):
    """The coach from x0 to x0 + 2.6 m: a floor and a roof 2.2 m up, with the ends."""
    c.polygon([(x0, 0), (x0 + 2.6, 0), (x0 + 2.6, 2.2), (x0, 2.2)], color=color, width=0.8)


@figure("m1-02-galilean-frames", size=(FULL, 2.3), panels=2, ratios=(2.9, 4.4), alt=ALT)
def frames(a, b):
    # (a) the frame of the train: the train is at rest
    coach(a, -0.3)
    hand = ph.person(a, (0.2, 0), h=PH, arm=0.0)
    x = hand[0] + R
    ys = [H - 0.5 * G * t * t for t in TS]
    a.curve([(x, H), (x, 0)], color="accent")
    for y in ys:
        ball(a, (x, y + R if y < R else y), R, color="accent", k=0.5)
    ph.coord_axes(a, (1.55, 0.25), length=0.45, labels=("x'", "y'"))
    a.vector((1.9, 1.5), (0, -0.6), color="ink", label=r"\mathbf{g}", pos="right")
    a.caption = "frame of the train, S'"
    # (b) the frame of the ground: the coach moves at V0
    ph.ground(b, -0.5, 4.3, 0.0)
    coach(b, -0.3, color="muted")
    ph.person(b, (0.2, 0), h=PH, arm=0.0, color="muted")
    coach(b, -0.3 + V0 * TF)
    ph.person(b, (0.2 + V0 * TF, 0), h=PH, arm=0.0)
    ts = np.linspace(0, TF, 60)
    b.curve(np.stack([x + V0 * ts, H - 0.5 * G * ts * ts], axis=1), color="accent")
    for t in TS:
        y = H - 0.5 * G * t * t
        ball(b, (x + V0 * t, y + R if y < R else y), R, color="accent", k=0.5)
    b.vector((0.6, 1.98), (0.9, 0), color="ink")
    b.label((1.5, 1.98), r"\mathbf{v}_0 = 3.0\ \mathrm{m/s}", pos="right", halo=True)  # crosses the grey coach
    ph.coord_axes(b, (3.25 + 0.1, 0.25), length=0.45, labels=("x", "y"))
    b.caption = "frame of the ground, S"
