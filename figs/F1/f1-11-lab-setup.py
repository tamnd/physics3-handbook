"""F1, Chapter 11, fig:phe-lab-setup. The lab of sec:phe-drops-lab: a dropper held upright over a cup on a kitchen
scale; drops fall into the cup one at a time. The inset shows the tip of the dropper with its outer radius r. Not to
scale.
"""

import math

from phb.figlib import figure, style, tint

XD, TIP = 1.2, 1.25                                # the axis of the dropper and the level of its tip
R_OUT, R_IN = 0.07, 0.045                          # the outer and the inner radius of the tube as drawn
IX, IY, IR = 2.75, 1.55, 0.55                      # the centre and the radius of the inset

RB, BETA = 0.22, math.radians(40)                 # the ball of the drop in the inset, and where its neck joins it


def hanging_drop(x0, tip, w):
    """A smooth drop that hangs from the outer edges of a tip of half width w: a short neck that bends in from the edge
    and joins a round ball, as in fig:phe-dropper."""
    yc = tip - 0.24
    j = (RB * math.cos(BETA), yc + RB * math.sin(BETA))
    d = (math.sin(BETA), -math.cos(BETA))
    p0, p1, p2, p3 = (w, tip), (w, tip - 0.04), (j[0] - 0.05 * d[0], j[1] - 0.05 * d[1]), j
    neck = []
    for i in range(13):
        t = i / 12
        k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3)
        ctl = (p0, p1, p2, p3)
        neck.append((sum(kk * q[0] for kk, q in zip(k, ctl)), sum(kk * q[1] for kk, q in zip(k, ctl))))
    turns = [BETA - (BETA + math.pi / 2) * i / 40 for i in range(1, 41)]
    ball = [(RB * math.cos(t), yc + RB * math.sin(t)) for t in turns]
    right = neck + ball
    left = [(-x, y) for x, y in reversed(right[:-1])]
    return [(x0 + x, y) for x, y in right + left]


ALT = ("A kitchen scale seen from the side, with a small cup on it, marked scale and cup. A dropper of glass stands "
       "upright above the cup, with a rubber bulb at its top, marked dropper. Two drops of light blue water fall "
       "from its tip into the cup, which holds a little water. A thin line leads from the tip to a round inset at "
       "the right. The inset shows the tip, larger: the two walls of the tube and a drop that hangs from their outer "
       "edges, with a double arrow from the middle of the tip to its outer edge, marked r.")


@figure("f1-11-lab-setup", size=(3.5, 2.6), alt=ALT)
def lab_setup(c):
    water = tint("series1", 0.7)
    c.rounded_rect(0.45, 0.0, 1.95, 0.24, 0.04, color="ink", width=0.7, fill=tint("ink", 0.9))
    c.rounded_rect(1.45, 0.06, 1.85, 0.18, 0.02, color="ink", width=0.5, fill="white")
    c.text((0.45, 0.12), "scale", pos="left", gap=4)
    cup = [(0.9, 0.24), (1.5, 0.24), (1.6, 0.72), (0.8, 0.72)]
    c.polygon([(0.9, 0.24), (1.5, 0.24), (1.53, 0.38), (0.87, 0.38)], fill=water, color=None)
    c.polygon(cup, color="ink", width=0.8)
    c.text((0.8, 0.6), "cup", pos="left", gap=4)
    c.polygon([(XD - R_IN, TIP + 0.05), (XD + R_IN, TIP + 0.05), (XD + R_IN, 1.9), (XD - R_IN, 1.9)], fill=water,
              color=None)
    for s in (-1, 1):
        c.polygon([(XD + s * R_IN, TIP), (XD + s * R_OUT, TIP), (XD + s * 0.1, 2.15), (XD + s * 0.075, 2.15)],
                  fill=tint("ink", 0.8), color="muted", width=style.CTRL)
    c.rounded_rect(XD - 0.14, 2.15, XD + 0.14, 2.5, 0.12, color="ink", width=0.7, fill=tint("ink", 0.6))
    c.text((XD - 0.14, 2.3), "dropper", pos="left", gap=4)
    for y in (1.05, 0.86):
        c.circle((XD, y), 0.045, color="series1", width=0.6, fill=water)
    c.path([(XD + R_OUT + 0.03, TIP), (IX - IR * 0.92, IY - IR * 0.38)], color="muted", width=0.5)
    c.circle((IX, IY), IR, color="muted", width=0.6, fill="white")
    w_in, w_out, tip = 0.1, 0.2, IY + 0.05
    c.polygon([(IX - w_in, tip), (IX + w_in, tip), (IX + w_in, IY + IR * 0.8), (IX - w_in, IY + IR * 0.8)], fill=water,
              color=None)
    drop = hanging_drop(IX, tip, w_out)
    c.polygon(drop, fill=water, color="series1", width=0.8)
    for s in (-1, 1):
        c.polygon([(IX + s * w_in, tip), (IX + s * w_out, tip), (IX + s * w_out, IY + IR * 0.8),
                   (IX + s * w_in, IY + IR * 0.8)], fill=tint("ink", 0.8), color="muted", width=style.CTRL)
    c.arrow((IX, tip - 0.06), (IX + w_out, tip - 0.06), both=True, width=style.CTRL)
    c.label((IX + w_out / 2, tip - 0.06), "r", pos="below", gap=2)
