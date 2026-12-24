"""B1, Chapter 10, fig:col-second-bow, Section 4 (the second bow). A ray of sunlight that enters a round drop
(n = 1.333) below its centre, at the rainbow ray of two reflections, b = sin 71.84 = 0.950 (_b1_10.bow with k = 2),
and is reflected twice inside (_b1_10.drop_path, flipped). It leaves at the upper left, heading down to the left
at D - 180 = 50.9 degrees from the direction back toward the Sun, and crosses the line of the entering light."""

import math

from phb.figlib import figure, tint

from _b1_10 import bow, drop_path

ALT = ("A circle stands for a drop of water, with a dashed horizontal line through its centre. A ray labelled "
       "sunlight comes from the left, below the dashed line, and meets the lower left of the circle near its "
       "edge. Inside, it crosses to the lower right, is reflected, crosses to the upper right, is reflected "
       "again, and crosses to the upper left, where it leaves. It heads down to the left, crossing the incoming "
       "ray. A dashed horizontal line through the point where it leaves points back toward the Sun, and the "
       "angle between it and the ray is labelled 51°.")

TI, TR, ANG = bow(1.333, 2)
B = math.sin(math.radians(TI))
PTS, U = drop_path(B, 1.333, k=2, flip=True)
assert round(TI, 2) == 71.84 and round(ANG, 1) == 50.9
assert round(math.degrees(math.atan2(-U[1], -U[0])), 1) == 50.9 and PTS[3][1] > 0


@figure("b1-10-second-bow", size=(4.4, 3.2), alt=ALT)
def second_bow(c):
    c.circle((0, 0), 1.0, color="ink", width=1.0, fill=tint("accent", 0.9))
    c.segment((-2.9, 0), (1.3, 0), color="muted", width=0.6, dash="dashed")
    c.arrow((-2.9, -B), PTS[0], color="accent", width=1.2)
    c.text((-2.8, -B), "sunlight", pos="below right")
    for p, q in zip(PTS, PTS[1:]):
        c.arrow(p, q, color="accent", width=1.2)
    p3 = PTS[3]
    q = (p3[0] + 3.0 * U[0], p3[1] + 3.0 * U[1])
    c.arrow(p3, q, color="accent", width=1.2)
    c.segment(p3, (p3[0] - 1.6, p3[1]), color="muted", width=0.6, dash="dashed")
    c.text((p3[0] - 1.6, p3[1]), "back toward the Sun", pos="above right")
    c.angle(p3, (p3[0] - 1, p3[1]), q, label=r"51^\circ", r=30)
    c.view(-3.0, 1.4, -2.3, 1.3)
