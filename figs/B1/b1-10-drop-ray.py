"""B1, Chapter 10, fig:col-drop-ray, Section 4 (a ray in a drop), eq:col-deviation, ex:col-drop-half. A ray of
sunlight travels to the right at the height b = 0.86 of the radius above the centre of a round drop (n = 1.333).
_b1_10.drop_path gives the points where it meets the surface: it enters at the upper left, is reflected once at the
back and leaves at the bottom, heading down to the left at 180 - D = 42.1 degrees from the direction back toward
the Sun (_b1_10.bow). The angles theta_i and theta_r are marked at the point of entry."""

import math

from phb.figlib import figure, tint

from _b1_10 import bow, drop_path

ALT = ("A circle stands for a drop of water. A dashed horizontal line passes through its centre. A ray comes from "
       "the left, labelled sunlight, at the height b above the dashed line, marked by a double arrow. It meets the "
       "upper left of the circle, where a dashed line along the radius marks the normal. The angle between the "
       "normal and the ray outside is labelled theta i, and the angle between the normal and the ray inside is "
       "labelled theta r. Inside, the ray crosses to the right side of the circle, is reflected there, and crosses "
       "down to the bottom of the circle. It leaves heading down to the left. A dashed horizontal line through the "
       "point where it leaves points back toward the Sun, and the angle between it and the ray is labelled 180 "
       "degrees minus D.")

B = 0.86
PTS, U = drop_path(B, 1.333)
TI, TR, ANG = bow(1.333)
assert round(math.degrees(math.atan2(-U[1], -U[0])), 1) == 42.1 and round(math.degrees(math.asin(B)), 1) == 59.3


@figure("b1-10-drop-ray", size=(4.4, 3.3), alt=ALT)
def drop_ray(c):
    c.circle((0, 0), 1.0, color="ink", width=1.0, fill=tint("accent", 0.9))
    c.segment((-2.7, 0), (1.3, 0), color="muted", width=0.6, dash="dashed")
    p0, p1, p2 = PTS
    c.arrow((-2.7, B), p0, color="accent", width=1.2)
    c.text((-2.6, B), "sunlight", pos="above right")
    c.path([(-2.2, 0.0), (-2.2, B)], color="ink", width=0.6, arrow="<->")
    c.label((-2.2, B / 2), "b", pos="left")
    c.segment((0, 0), (1.55 * p0[0], 1.55 * p0[1]), color="muted", width=0.6, dash="dashed")
    c.arrow(p0, p1, color="accent", width=1.2)
    c.arrow(p1, p2, color="accent", width=1.2)
    q = (p2[0] + 2.0 * U[0], p2[1] + 2.0 * U[1])
    c.arrow(p2, q, color="accent", width=1.2)
    c.angle(p0, (1.55 * p0[0], 1.55 * p0[1]), (p0[0] - 1, p0[1]), label=r"\theta_\mathrm{i}", r=22)
    c.angle(p0, (0, 0), p1, label=r"\theta_\mathrm{r}", r=24)
    c.segment(p2, (p2[0] - 1.9, p2[1]), color="muted", width=0.6, dash="dashed")
    c.text((p2[0] - 1.9, p2[1]), "back toward the Sun", pos="above right")
    c.angle(p2, (p2[0] - 1, p2[1]), q, label=r"180^\circ - D", r=30)
    c.view(-2.8, 1.5, -2.45, 1.45)
