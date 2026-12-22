"""B1, Chapter 4, fig:bdy-pendulum-walk. Walking as an inverted pendulum: the stance leg of length L stays straight,
and the hip, with the centre of mass, moves on an arc of radius L about the foot. At the top of the arc the body needs
the acceleration v^2/L toward the foot; gravity can give at most g, so the walk holds only while v^2/(g L) <= 1. The
drawing is a model: a point mass at the hip and a stiff leg."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

L = 1.0
TH = 18.0   # the angle of the stance leg from the vertical, in degrees, in the drawing

ALT = ("A foot on the ground at the centre and a straight stance leg of length L up to the hip, tilted a little "
       "forward. A dashed arc about the foot shows the path of the hip, from behind to in front. A dot at the hip "
       "marks the centre of mass. An arrow along the arc at the hip is labelled v, an arrow from the hip toward the "
       "foot is labelled v squared over L, and a downward arrow at the hip is labelled g. A second, thin leg swings "
       "behind.")


@figure("b1-04-pendulum-walk", size=(3.4, 2.4), alt=ALT)
def walk(c):
    ph.ground(c, -1.0, 1.0, 0.0)
    foot = np.array([0.0, 0.0])
    t = math.radians(TH)
    hip = foot + L * np.array([math.sin(t), math.cos(t)])
    c.arc(foot, L, 90 - 35, 90 + 35, color="muted", width=0.5, dash="dashed")
    c.segment(foot, hip, color="ink", width=1.6)
    c.segment(hip, hip + 0.95 * L * np.array([-math.sin(1.4 * t), -math.cos(1.4 * t)]), color="muted",
              width=0.8)
    c.label((foot + hip) / 2, "L", pos="right")
    c.point(hip, r=2.6)
    tang = np.array([math.cos(t), -math.sin(t)])
    c.arrow(hip, hip + 0.45 * tang, color="ink", label="v", pos="above")
    c.arrow(hip, hip - 0.4 * (hip - foot) / L, color="accent")
    c.label(hip + (-0.24, -0.28), r"v^2/L", pos="left", color="accent")   # left of the trailing leg
    c.arrow(hip + (0.08, 0), hip + (0.08, -0.4), color="ink", label="g", pos="right")
    c.point(foot, r=2.0)
