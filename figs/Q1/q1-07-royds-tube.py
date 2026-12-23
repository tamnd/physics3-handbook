"""Q1, Chapter 7, fig:dcy-royds-tube. The apparatus of Rutherford and Royds (1909), a scheme in a vertical cut after
their description, not to scale (the outer tube T was 7.5 cm long and 1.5 cm wide, the thin tube A 1.5 cm long;
both are drawn wider here so that the labels fit). The emanation fills A; its alpha particles cross the thin wall
of A into the empty tube T. The mercury H rises from below and pushes the gas of T into the spectrum tube V, which
carries two electrodes."""

import math

from phb.figlib import WIDE, figure, style

ALT = ("A scheme in a vertical cut. A thin vertical glass tube labelled A sits inside a wider glass tube labelled T. A"
       " narrow tube from the top of A goes up to a tap. The bottom of T opens into a tube full of mercury, labelled "
       "H, that can rise. At the top of T a fine capillary tube labelled V carries two electrodes. Short arrows from A"
       " point outward through its wall into T.")

TW, TL = 3.0, 5.5          # drawn width and length of T (not to scale)
AW, AL = 0.5, 2.0          # drawn width and length of A
A_BOT = 2.2                # the bottom of A above the bottom of T
HW = 0.3                   # the half width of the mercury tube


@figure("q1-07-royds-tube", size=(WIDE, 3.4), alt=ALT)
def royds(c):
    w, h = TW / 2, AW / 2
    glass = dict(color="ink", width=style.VECTOR)
    arm0, arm1 = TL - 0.6, TL - 0.4          # the side arm from T to V
    vx0, vx1 = w + 0.9, w + 1.1              # the capillary V
    # the outer tube T, open at the bottom into the mercury tube
    c.path([(-HW, 0), (-w, 0), (-w, TL), (-0.1, TL)], **glass)
    c.path([(HW, 0), (w, 0), (w, arm0)], **glass)
    c.path([(w, arm1), (w, TL), (0.1, TL)], **glass)
    c.text((w, 2.0), "T", pos="right", gap=4)
    # the mercury H in its tube, which rises into T
    c.region([(-HW, -1.6), (HW, -1.6), (HW, 0.0), (-HW, 0.0)], color="ink", k=0.55)
    c.path([(-HW, -1.6), (-HW, 0)], **glass)
    c.path([(HW, -1.6), (HW, 0)], **glass)
    c.text((HW, -0.9), "H", pos="right", gap=4)
    c.arrow((-0.8, -1.4), (-0.8, -0.3), color="ink", width=style.CTRL)
    # the thin tube A and its stem up through the top of T to a tap
    r, n = 0.2, 8                             # the corner radius of A and the points per corner
    fill = []
    for cx, cy, a0 in ((h - r, A_BOT + r, -90), (h - r, A_BOT + AL - r, 0), (-h + r, A_BOT + AL - r, 90),
                       (-h + r, A_BOT + r, 180)):
        fill += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cy + r * math.sin(math.radians(a0 + 90 * i / n)))
                 for i in range(n + 1)]
    c.region(fill, color="accent", k=0.75)
    c.rounded_rect(-h, A_BOT, h, A_BOT + AL, r, color="ink", width=style.CTRL)
    c.path([(-0.1, A_BOT + AL), (-0.1, TL + 0.8)], **glass)
    c.path([(0.1, A_BOT + AL), (0.1, TL + 0.8)], **glass)
    c.circle((0, TL + 1.1), 0.3, color="ink", width=style.VECTOR, fill="white")
    c.segment((-0.3, TL + 1.1), (0.3, TL + 1.1), color="ink", width=1.4)
    c.path([(-0.1, TL + 1.4), (-0.1, TL + 1.9)], **glass)
    c.path([(0.1, TL + 1.4), (0.1, TL + 1.9)], **glass)
    c.text((0.1, A_BOT + AL + 0.45), "A", pos="right", gap=4)
    # the alpha particles leave A through its wall
    for s in (-1, 1):
        for y0, dy in ((A_BOT + 0.4, -0.3), (A_BOT + 1.0, 0.0), (A_BOT + 1.6, 0.3)):
            c.arrow((s * (h + 0.04), y0), (s * (h + 0.6), y0 + dy), color="accent", width=style.CTRL)
    # the spectrum tube V on a side arm of T, with two electrodes
    c.path([(w, arm0), (vx1, arm0), (vx1, TL + 1.9)], **glass)
    c.path([(w, arm1), (vx0, arm1), (vx0, TL + 1.9)], **glass)
    c.segment((vx0, TL + 1.9), (vx1, TL + 1.9), **glass)
    for y in (TL + 0.2, TL + 1.6):
        c.segment((vx1, y), (vx1 + 0.6, y), color="ink", width=1.2)
        c.point((vx1, y), color="ink", r=1.6)
    c.text((vx1 + 0.6, TL + 0.9), "V", pos="right", gap=3)
