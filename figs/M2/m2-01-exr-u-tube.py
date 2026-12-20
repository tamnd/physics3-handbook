"""M2, Chapter 1, fig:sho-exr-u-tube, for exr:sho-u-tube. Liquid in a U-tube, moved from rest.

A tube of inner width 0.3 bent into a U; the liquid stood at the dashed line H at rest. Now the left surface is X
above it and the right surface X below it, so the two surfaces differ by 2x in height.
"""

import math

from phb.figlib import FULL, figure, style

R1, R2 = 0.65, 0.95      # inner and outer radius of the bend, centred at the origin
TOP, H, X = 2.4, 1.3, 0.35

ALT = ("A U-shaped glass tube with liquid in it. A dashed horizontal line marks the level of the liquid at rest. The "
       "liquid in the left arm stands a height x above the line, and in the right arm a height x below it.")


def arc(r, a0, a1, n=40):
    return [(r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


@figure("m2-01-exr-u-tube", size=(FULL * 0.55, 2.4), alt=ALT)
def utube(c):
    hl, hr = H + X, H - X
    pts = [(-R2, hl)] + arc(R2, 180, 360) + [(R2, hr), (R1, hr)] + arc(R1, 360, 180) + [(-R1, hl)]
    c.region(pts, color="accent", k=0.55)
    for r in (R1, R2):
        c.path([(-r, TOP)] + arc(r, 180, 360) + [(r, TOP)], color="ink", width=style.CURVE)
    c.segment((-R2 - 0.35, H), (R2 + 0.35, H), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-R2 - 0.2, H), (-R2 - 0.2, hl), color="ink", width=style.CTRL, arrow="<->")
    c.label((-R2 - 0.2, H + X / 2), "x", pos="left", gap=2)
    c.segment((R2 + 0.2, hr), (R2 + 0.2, H), color="ink", width=style.CTRL, arrow="<->")
    c.label((R2 + 0.2, H - X / 2), "x", pos="right", gap=2)
