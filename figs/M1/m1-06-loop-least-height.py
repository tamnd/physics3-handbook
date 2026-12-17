"""M1, Chapter 6, fig:loop-least-height. (a) A block starts from rest at the height h = 5R/2 and slides down a ramp into
a vertical loop of radius R, without friction. (b) The free-body diagram at the top of the loop: F_g and F_N both
point down, toward the centre; the net force mg + F_N = m v^2 / R."""

import math

from _m1_06 import box, dot, force, ground

from phb.figlib import FULL, figure, style, tint

R = 1.0
HMIN = 2.5 * R
assert abs(HMIN * 5.0 - 12.5) < 1e-12  # R = 5.0 m in ex:loop-least-height

ALT = ("Left: a ramp starts at the height h at the left and curves down to the floor, where the track runs into a "
       "vertical circular loop of radius R and then out to the right. A block sits at rest at the top of the ramp. "
       "Right: the free-body diagram of the block at the top of the loop: a dot with two arrows that point down, the "
       "weight F_g and the normal force F_N, and the word centre below.")


@figure("m1-06-loop-least-height", size=(FULL, 2.6), alt=ALT)
def loop(c):
    ground(c, -3.6, 2.2, 0.0)
    # ramp: from (-3.2, HMIN) down to (0, 0), a smooth curve with zero slope at the bottom
    ramp = [(-3.2 + 3.2 * s, HMIN * (1 - s) ** 2) for s in [i / 80 for i in range(81)]]
    c.path(ramp, color="ink", width=style.CURVE)
    c.circle((0.0, R), R, color="ink", width=style.CURVE)
    c.segment((0.0, 0.0), (2.0, 0.0), color="ink", width=style.CURVE)
    sb = 0.09
    box(c, -3.2 + 3.2 * sb, HMIN * (1 - sb) ** 2, 0.3, 0.22,
        angle=math.degrees(math.atan(-2 * HMIN * (1 - sb) / 3.2)), fill=tint("accent", 0.5))
    c.arrow((-3.45, 0.0), (-3.45, HMIN), color="ink", width=style.CTRL, both=True, label="h", pos="left", at=0.5)
    c.helper((-3.45, HMIN), (-3.2, HMIN))
    c.point((0.0, R))
    c.arrow((0.0, R), (R * math.cos(math.radians(30)), R + R * math.sin(math.radians(30))), color="ink",
            width=style.CTRL, label="R", pos="below right", at=0.55)
    c.point((0.0, 2 * R), color="accent")
    c.arrow((0.25, 2 * R + 0.15), (-0.35, 2 * R + 0.15), color="ink", width=style.VECTOR, label=r"\mathbf{v}",
            pos="above")
    c.text((-3.6, 2.85), "(a)", pos="right")
    # (b) free-body diagram
    p = (4.2, 1.9)
    dot(c, p)
    force(c, (p[0] - 0.12, p[1]), (0, -1.0), r"\mathbf{F}_g", pos="left")
    force(c, (p[0] + 0.12, p[1]), (0, -0.6), r"\mathbf{F}_N", pos="right")
    c.helper((p[0], p[1] - 1.2), (p[0], p[1] - 1.7))
    c.point((p[0], p[1] - 1.9))
    c.text((p[0], p[1] - 1.9), "centre", pos="below", size="footnotesize")
    c.text((3.3, 2.85), "(b)", pos="right")
