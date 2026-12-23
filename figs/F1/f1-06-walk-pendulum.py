"""F1, Chapter 6, fig:smy-walk-pendulum. A walker as an inverted pendulum. The foot on the ground is the pivot, the
straight leg of length L carries the hip, and the hip moves on an arc of radius L at the speed v. At the top of the
arc the hip needs the acceleration v^2/L towards the foot, and gravity g gives at most g. Not to scale.
"""

import math

from phb.figlib import HALF, figure

FOOT = (1.2, 0.25)
LEG = 1.55
HIP = (FOOT[0], FOOT[1] + LEG)

ALT = ("A walker drawn as lines: a straight leg from a foot on the ground up to the hip, the body and head above the "
       "hip and a second leg swinging behind. A dashed arc of radius L about the foot passes through the hip. At the "
       "hip an arrow along the arc to the right is marked v, an arrow down the leg towards the foot is marked v "
       "squared over L, and an arrow down beside the walker is marked g. The leg is marked L.")


@figure("f1-06-walk-pendulum", size=(HALF, 2.6), alt=ALT)
def walk_pendulum(c):
    c.path([(0.1, FOOT[1]), (2.4, FOOT[1])], color="ink", width=0.8)
    pts = [(FOOT[0] + LEG * math.cos(math.radians(a)), FOOT[1] + LEG * math.sin(math.radians(a)))
           for a in range(60, 121, 2)]
    c.path(pts, color="muted", width=0.6, dash="dashed")
    c.path([FOOT, HIP], color="ink", width=1.6)
    c.path([HIP, (FOOT[0] - 0.45, FOOT[1] + 0.25)], color="ink", width=1.2)
    c.path([HIP, (HIP[0] + 0.05, HIP[1] + 0.6)], color="ink", width=1.4)
    c.circle((HIP[0] + 0.07, HIP[1] + 0.75), 0.13, color="ink", width=1.0)
    c.point(HIP, color="accent", r=2.4)
    c.arrow((HIP[0] + 0.08, HIP[1] + 0.02), (HIP[0] + 0.55, HIP[1] - 0.04), width=1.0, color="accent")
    c.label((HIP[0] + 0.55, HIP[1] - 0.04), "v", pos="right", gap=2, color="accent")
    c.arrow((HIP[0] + 0.12, HIP[1] - 0.08), (HIP[0] + 0.12, HIP[1] - 0.55), width=1.0)
    c.label((HIP[0] + 0.12, HIP[1] - 0.45), r"v^{2}/L", pos="right", gap=3)
    c.arrow((2.15, 1.2), (2.15, 0.75), width=1.0)
    c.label((2.15, 0.95), "g", pos="right", gap=2)
    c.label((FOOT[0], FOOT[1] + 0.55), "L", pos="left", gap=3)
