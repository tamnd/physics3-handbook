"""M3, Chapter 6, fig:sml-exr-ring (exr:sml-ring). Three equal beads on a fixed horizontal ring, 120 degrees apart,
seen from above, joined by three equal springs along the ring. The arrows mark the moves s_1, s_2 and s_3 along the
ring, all counted the same way round."""

import math

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

RING, RB = 1.0, 0.11
ANG = (90.0, 210.0, 330.0)
assert all(abs((ANG[(i + 1) % 3] - ANG[i]) % 360 - 120) < 1e-9 for i in range(3))
ALT = ("A circle seen from above with three beads on it, at the top, the lower left and the lower right. Zigzag "
       "springs run along the circle between each pair of neighbours. Beside each bead a short curved arrow along "
       "the circle, counterclockwise, is marked s 1, s 2 and s 3.")


def zigzag_arc(c, a0, a1, coils=6, amp=0.06):
    n = 2 * coils
    lead = 6.0
    pts = [(RING * math.cos(math.radians(a0)), RING * math.sin(math.radians(a0)))]
    b0, b1 = a0 + lead, a1 - lead
    pts.append((RING * math.cos(math.radians(b0)), RING * math.sin(math.radians(b0))))
    for i in range(n):
        t = math.radians(b0 + (i + 0.5) * (b1 - b0) / n)
        r = RING + amp * (1 if i % 2 == 0 else -1)
        pts.append((r * math.cos(t), r * math.sin(t)))
    pts.append((RING * math.cos(math.radians(b1)), RING * math.sin(math.radians(b1))))
    pts.append((RING * math.cos(math.radians(a1)), RING * math.sin(math.radians(a1))))
    c.path(pts, color="ink", width=ph.PART)


@figure("m3-06-exr-ring", size=(HALF, 2.4), alt=ALT)
def ring(c):
    c.circle((0.0, 0.0), RING, color="muted", width=style.CTRL, dash="dashed")
    gap = math.degrees(RB / RING) + 2
    for i in range(3):
        zigzag_arc(c, ANG[i] + gap, ANG[(i + 1) % 3] - gap + (360 if i == 2 else 0))
    for i, a in enumerate(ANG):
        p = (RING * math.cos(math.radians(a)), RING * math.sin(math.radians(a)))
        ph.ball(c, p, r=RB, fill="muted", k=0.7)
        ro = RING + 0.28
        t = np.radians(np.linspace(a - 10, a + 14, 20))
        c.path(np.stack([ro * np.cos(t), ro * np.sin(t)], axis=1), color="accent", width=style.CURVE, arrow="->")
        c.label((ro * math.cos(math.radians(a + 2)), ro * math.sin(math.radians(a + 2))), f"s_{i + 1}",
                pos=a, color="accent", gap=4)
    c.point((0.0, 0.0), color="muted", r=1.4)
    c.view(-1.6, 1.6, -1.25, 1.6)
