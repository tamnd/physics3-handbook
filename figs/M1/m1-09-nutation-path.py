"""M1, Chapter 9, fig:nutation-path. The path of the free end of the axle, not to scale: its height against the angle
of precession phi. With t a phase, x = A t - B e(t) sin t and y = -C/2 + (C/2) e(t) cos t, where e(t) = exp(-0.06 t)
damps the bobbing. (a) Let go at rest: A = B, cusps on the start level. (b) A push against the precession: B > A,
loops."""

import math

from phb.figlib import figure, style

ALT = ("Two graphs of the height of the free end of the axle against the angle of precession phi, not to scale. Left, "
       "let go at rest: the path starts on the start level, drops, and repeats in arches whose tops are sharp cusps "
       "on the start level. Right, pushed back against the precession: the path makes small loops at the top. In "
       "both a dashed line shows the mean path, a little below the start level, and the bobbing dies away to the "
       "right.")

C = 0.55          # the full dip, in the units of the drawing
SX = 0.135        # the drawing units of phi per radian of phase
TURNS, DAMP = 4.6, 0.06


def panel(c, A, B, cap):
    c.view(-0.4, 4.5, -1.0, 0.75)
    pts = []
    n = 900
    for k in range(n + 1):
        t = 2 * math.pi * TURNS * k / n
        e = math.exp(-DAMP * t)
        pts.append((SX * (A * t - B * e * math.sin(t)), -C / 2 + C / 2 * e * math.cos(t)))
    c.segment((-0.2, 0), (4.1, 0), color="muted", width=style.CONSTR)
    c.text((4.1, 0.1), "start", pos="above left", color="mutedtext")
    c.segment((0, -C / 2), (4.1, -C / 2), color="ink", width=style.CTRL, dash="dashed")
    c.curve(pts, color="accent")
    c.path([(-0.2, -0.85), (4.25, -0.85)], color="ink", width=style.AXIS, arrow="->")
    c.label((4.25, -0.85), r"\phi", pos="right")
    c.path([(-0.2, -0.85), (-0.2, 0.55)], color="ink", width=style.AXIS, arrow="->")
    c.text((-0.2, 0.55), "height", pos="right")
    c.caption = cap


@figure("m1-09-nutation-path", size=(4.77, 2.0), panels=2, alt=ALT)
def nutation(a, b):
    panel(a, 1.0, 1.0, "let go at rest")
    panel(b, 1.0, 1.8, "pushed back")
