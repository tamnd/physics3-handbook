"""B1, Chapter 5, fig:bik-exr-fork, problem exr:bik-bent-fork. The front of a road bicycle from the side, with the front
to the right, in two frames: the steering axis (dashed), the wheel on the straight fork (solid, offset 45 mm) and on
the bent fork (dashed, offset 30 mm). Both wheels stand on the ground with the same axis, so the bent fork puts the
axle and the contact point farther back. The problem has the head angle 73 degrees and r = 0.34 m; to scale the two
contact points would be only 16 mm apart, so the drawing is not to scale: head angle 62 degrees and offsets 100 and
50 mm. The asserts check the trails of the problem, 56.9 mm and 72.6 mm, and that the drawing keeps their order."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

R, TH = 0.34, math.radians(73.0)                     # the problem
TH_D = math.radians(62.0)                            # the drawing
U = np.array([-math.cos(TH_D), math.sin(TH_D)])
N = np.array([math.sin(TH_D), math.cos(TH_D)])
FORKS = ((0.045, 0.10, "solid", r"45\ \mathrm{mm}", -0.1), (0.030, 0.05, "dashed", r"30\ \mathrm{mm}", -0.1))


def trail(d: float, th: float = TH) -> float:
    return (R * math.cos(th) - d) / math.sin(th)


assert round(1000 * trail(0.045), 1) == 56.9 and round(1000 * trail(0.030), 1) == 72.6
assert 0 < trail(0.10, TH_D) < trail(0.05, TH_D)

ALT = ("Two frames, a and b, each a front wheel from the side, with the front to the right, on a hatched ground. "
       "In each, a dashed straight line, the steering axis, runs up and back from a point on the ground, and the "
       "fork comes down along it and bends forward to the axle. In a the fork is solid and holds the axle 45 "
       "millimetres ahead of the axis. In b the fork is dashed and holds the axle 30 millimetres ahead of the axis, "
       "and the wheel and its contact point are farther behind the point where the axis meets the ground.")


@figure("b1-05-exr-fork", size=(4.5, 2.7), panels=2, alt=ALT)
def exr_fork(*cs):
    s0, s1 = 0.74 / math.sin(TH_D), 0.88 / math.sin(TH_D)
    for c, (d_real, d, dash, lab, off), cap in zip(cs, FORKS, ("straight fork", "bent fork")):
        c.caption = cap
        ph.ground(c, -0.55, 0.3, 0.0)
        c.segment(-0.06 * U, 0.95 * U, color="muted", width=0.8, dash="dashed")
        c.segment(s0 * U, s1 * U, color="ink", width=3.0)
        ct = trail(d, TH_D)
        ax = np.array([-ct, R])
        foot = ax - d * N
        c.circle(ax, R, color="ink", width=1.2, dash=dash)
        c.path([s0 * U, foot + 0.12 * U, ax], color="ink", width=1.6, dash=dash, smooth=True)
        c.point(ax, r=1.8)
        c.point((-ct, 0), r=2.0)
        c.point((0, 0), r=2.0)
        ph.dimension(c, foot, ax, lab, offset=off)
        c.view(-0.55, 0.3, -0.1, 0.95)
