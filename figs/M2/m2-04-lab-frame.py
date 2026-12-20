"""M2, Chapter 4, fig:cpl-lab-frame (sec:cpl-coupled-pendulums). One frame of the video of the beats for d = 0.50 m,
drawn from the simulated run at t = 4 s, as the phone sees it: a pinhole camera 1.5 m from the middle of the cord, at
45 degrees to it and at the height of the bottles, looking at the middle of the cord. The set-up is that of
fig:cpl-lab-setup (D = 1.20 m, S = 1.22 m, d = 0.50 m, L = 0.50 m). Each bottle swings across the cord as in
eq:cpl-beats with the start x1 = 8 cm, x2 = 0, and h, omega1 and omega2 from the model of the cord
(_m2_04_lab.model, in full precision: h = 8.43 cm, omega1 = 4.0976 rad/s, omega2 = 4.2817 rad/s). Simulated, not a
measurement. The dots are the positions of each cap in the 45 frames before (30 frames per second), as Tracker shows
them: one swing."""

import math

import numpy as np

from _m2_04 import bottle
from _m2_04_lab import D, L, model
from phb.figlib import FULL, figure

ALT = ("A frame of a simulated video, not a measurement, seen at an angle: the backs of two chairs, the near one "
       "on the left and larger, the far one on the right and smaller, with a cord between their tops. Two bottles "
       "hang on threads from the cord. Behind the cap of each bottle runs a curved line of dots. The line of bottle "
       "1, the nearer one, is long; the line of bottle 2 is short. A small time stamp in a corner reads 4.00 s.")

d = 0.50
Hs, W1, W2, _ = model(d)
TOP = 1.00
T = 4.0
CAM = np.array([D / 2 - 1.5 * math.cos(math.pi / 4), -1.5 * math.sin(math.pi / 4), 0.55])
AIM = np.array([D / 2, 0.0, 0.62])
FWD = (AIM - CAM) / np.linalg.norm(AIM - CAM)
RIGHT = np.cross(FWD, [0, 0, 1.0])
RIGHT /= np.linalg.norm(RIGHT)
UP = np.cross(RIGHT, FWD)
F, CX, CY = 7.0, 4.25, 3.0          # the focal length and the centre of the picture, units of the drawing


def proj(p):
    v = np.asarray(p, float) - CAM
    z = v @ FWD
    return (CX + F * (v @ RIGHT) / z, CY + F * (v @ UP) / z)


def depth(p):
    return (np.asarray(p, float) - CAM) @ FWD


def swing(t):
    """x1, x2 (m) across the cord, toward the camera positive: eq:cpl-beats from x1 = 8 cm, x2 = 0."""
    q1, q2 = 0.08 * np.cos(W1 * t), 0.08 * np.cos(W2 * t)
    return (q1 + q2) / 2, (q1 - q2) / 2


@figure("m2-04-lab-frame", size=(FULL * 0.8, 3.0), alt=ALT)
def lab_frame(c):
    c.view(0, 8.5, 0, 6.0)
    c.polygon([(0.15, 0.15), (8.35, 0.15), (8.35, 5.85), (0.15, 5.85)], color="ink", width=0.8)
    for x0, f in ((0.0, -1), (D, 1)):
        for y in (-0.2, 0.2):
            c.path([proj((x0, y, 0.25)), proj((x0, y, TOP))], color="ink", width=1.0)
        c.path([proj((x0, -0.2, TOP)), proj((x0, 0.2, TOP))], color="ink", width=1.4)
        c.path([proj((x0, -0.2, 0.46)), proj((x0, 0.2, 0.46))], color="ink", width=0.6)
    k = ((D - d) / 2, (D + d) / 2)
    c.path([proj((0, 0, TOP)), proj((k[0], 0, TOP - Hs)), proj((k[1], 0, TOP - Hs)), proj((D, 0, TOP))],
           color="ink", width=0.7)
    ts = T - np.arange(46) / 30.0
    x1s, x2s = swing(ts)
    for i, (xk, xs) in enumerate(((k[0], x1s), (k[1], x2s))):
        knot = np.array([xk, 0.0, TOP - Hs])
        r = L - 0.12                       # from the knot to the cap

        def cap(x):
            a = math.asin(x / L)
            return knot + r * np.array([0.0, -math.sin(a), -math.cos(a)])

        for x in xs[1:]:
            c.point(proj(cap(x)), r=0.9, color="accent")
        p = cap(xs[0])
        a = math.asin(xs[0] / L)
        mid = knot + L * np.array([0.0, -math.sin(a), -math.cos(a)])
        c.path([proj(knot), proj(p)], color="ink", width=0.5)
        z = depth(mid)
        top2 = np.array(proj(p))
        down = np.array(proj(mid)) - top2
        ang = math.degrees(math.atan2(down[0], -down[1]))
        bottle(c, tuple(top2), h=0.20 * F / z, w=0.065 * F / z, angle=ang)
        side = -1 if i else 1
        c.label(proj(mid + np.array([0.06 * side, 0.0, -0.06])), str(i + 1), pos="left" if i else "right",
                math=False)
    c.label((8.1, 5.6), r"t = 4.00\ \mathrm{s}", pos="left", size="footnotesize")
