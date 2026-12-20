"""M2, Chapter 1, fig:sho-exr-tunnel, for exr:sho-tunnel. A straight tunnel through a uniform Earth.

The Earth is a circle of radius R; the tunnel is a chord at the distance B from the centre O. A body in the tunnel at
the distance s from the middle of the tunnel is at the distance r from O. Gravity inside a uniform ball points to O
and has the size m g r/R; its part along the tunnel is m g s/R (the components are drawn).
"""

import math


from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R, B, S = 1.3, 0.55, 0.62      # drawing units: the radius, the distance of the tunnel from O, the body from the middle
EARTH = tint("series3", 0.85)
HALF = math.sqrt(R * R - B * B)

ALT = ("A circle for the Earth with its centre O and its radius R. A straight tunnel crosses it below the centre, "
       "along a chord. A small ball in the tunnel is at the distance s from the middle of the tunnel and at the "
       "distance r from O. An arrow from the ball points toward O, and dashed lines split it into a part along the "
       "tunnel, toward its middle, and a part across it.")


@figure("m2-01-exr-tunnel", size=(FULL * 0.6, 2.8), alt=ALT)
def tunnel(c):
    c.circle((0, 0), R, color="ink", width=style.CURVE, fill=EARTH)
    w = 0.05
    c.path([(-HALF, -B - w), (HALF, -B - w), (HALF, -B + w), (-HALF, -B + w)], color=None, closed=True, fill="white")
    c.segment((-HALF, -B - w), (HALF, -B - w), color="ink", width=style.CTRL)
    c.segment((-HALF, -B + w), (HALF, -B + w), color="ink", width=style.CTRL)
    o, p, m = (0.0, 0.0), (S, -B), (0.0, -B)
    c.point(o, "O", pos="above")
    c.segment(o, (-R * math.cos(math.radians(40)), R * math.sin(math.radians(40))), color="ink", width=style.CTRL)
    c.label((-0.5 * R * math.cos(math.radians(40)), 0.5 * R * math.sin(math.radians(40))), "R", pos="above right")
    c.segment(o, p, color="muted", width=style.CTRL, dash="dashed")
    c.label((0.3 * S, -0.3 * B), "r", pos="above right", gap=2)
    c.segment(o, m, color="muted", width=style.CONSTR, dash="dotted")
    c.segment((0, -B - 0.2), (S, -B - 0.2), color="ink", width=style.CTRL, arrow="<->")
    c.label((S / 2, -B - 0.2), "s", pos="below", gap=2)
    ph.ball(c, p, r=0.07, fill="ink", k=0.86)
    k = 0.45
    v = (-S * k, B * k)
    ph.force(c, p, v, None, kind="weight")
    ph.components(c, p, v, labels=(None, None), axis=0, color=ph.FORCES["weight"])
