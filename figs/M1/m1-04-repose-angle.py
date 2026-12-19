"""M1, Chapter 4, fig:repose-angle. A pile of dry sand stands at its angle of repose.

Left: the pile, with grains drawn on its slope; the slope makes the angle theta_r with the floor. Right: the free-body
diagram of one grain on the surface, which is about to slide: friction F_{f,s} = mu_s F_N up the slope, so that tan
theta_r = mu_s. The pile is drawn at 34 degrees, a typical angle for dry sand.
"""

import math

from _m1_04 import FRICTION, NORMAL, WEIGHT, Noise, body_dot, force, ground, mul, polar, rot

from phb.figlib import WIDE, figure, style, tint

TH = 34.0
H = 1.6

ALT = ("Left: a cone of sand on a floor, seen from the side as a triangle, with small grains drawn in it; the angle "
       "theta r between the side of the pile and the floor is marked. Right: the free-body diagram of a grain on the "
       "surface: the weight down, the normal force away from the slope, and the friction up the slope.")


@figure("m1-04-repose-angle", size=(WIDE, 1.9), panels=2, ratios=(1.4, 0.8), alt=ALT)
def repose(a, b):
    half = H / math.tan(math.radians(TH))
    ground(a, -half - 0.4, half + 0.4, 0)
    a.polygon([(-half, 0), (half, 0), (0, H)], fill=tint("series2", 0.8), color="ink", width=style.VECTOR)
    rng = Noise(3)
    for _ in range(140):
        x, y = (rng.uniform() * 2 - 1) * half, rng.uniform() * H
        if y < H * (1 - abs(x) / half) - 0.05:
            a.circle((x, y), 0.025, color="series2", width=0.3, fill="series2")
    a.arc((-half, 0), 0.8, 0, TH, color="ink", width=style.CTRL)
    a.label((-half - 0.1, 0.35), "\\theta_r", pos="left", size="footnotesize")
    a.segment((-half - 0.12, 0.33), (-half + 0.6, 0.18), color="ink", width=style.CONSTR)

    u = polar(1, TH)
    n = rot(u, 90)
    S = 1.2
    o = (0, 0)
    body_dot(b, o)
    force(b, o, (0, -S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, o, mul(S * math.cos(math.radians(TH)), n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(b, o, mul(S * math.sin(math.radians(TH)), u), "\\mathbf{F}_{f,s}", color=FRICTION, pos="right")
    b.segment(mul(-1.0, u), mul(1.0, u), color="muted", width=style.CONSTR, dash="dashed")
