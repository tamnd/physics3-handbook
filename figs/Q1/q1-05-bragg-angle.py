"""Q1, Chapter 5, fig:xry-bragg-angle. The angles of a Bragg reflection, drawn at theta = 25 degrees: the glancing
angle theta from the plane, the turn 2 theta of the beam from its incident direction, and the angle 90 degrees minus
theta from the normal that optics uses for mirrors."""

import math

from phb.figlib import WIDE, figure, style

ALT = ("A horizontal line labelled plane, with a dashed vertical line labelled normal above it. A ray comes down from "
       "the upper left to the point where the normal meets the plane, and a reflected ray goes up to the upper "
       "right. The angle between the incoming ray and the plane is labelled theta, and the angle between the "
       "reflected ray and the plane is labelled theta. A dotted line continues the incoming ray straight on below "
       "the plane, and the angle between this dotted line and the reflected ray is labelled 2 theta. The angle "
       "between the incoming ray and the normal is labelled 90 degrees minus theta.")

TH = math.radians(25)
CS, SN = math.cos(TH), math.sin(TH)
L = 2.6


@figure("q1-05-bragg-angle", size=(WIDE, 2.4), alt=ALT)
def bragg_angle(c):
    c.segment((-3.0, 0.0), (3.0, 0.0), color="ink", width=style.CURVE)
    c.text((3.0, 0.0), "plane", pos="above left", gap=4)
    c.segment((0.0, 0.0), (0.0, 1.9), color="ink", width=style.CTRL, dash="dashed")
    c.text((0.0, 1.9), "normal", pos="above", gap=3)
    c.arrow((-L * CS, L * SN), (0.0, 0.0), color="accent", width=style.VECTOR)
    c.arrow((0.0, 0.0), (L * CS, L * SN), color="accent", width=style.VECTOR)
    c.segment((0.0, 0.0), (L * CS, -L * SN), color="accent", width=style.CTRL, dash="dotted")
    c.angle((0.0, 0.0), (-CS, SN), (-1.0, 0.0), r=34, label=r"\theta")
    c.angle((0.0, 0.0), (1.0, 0.0), (CS, SN), r=34, label=r"\theta")
    c.arc((0.0, 0.0), 1.55, -25, 25, color="ink", width=style.CTRL)
    c.label((1.55 * math.cos(math.radians(-12)), 1.55 * math.sin(math.radians(-12))), r"2\theta", pos="right",
            gap=3)
    c.angle((0.0, 0.0), (0.0, 1.0), (-CS, SN), r=46, label=r"90^\circ - \theta")
