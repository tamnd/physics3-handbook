"""F1, Chapter 7, fig:scl-exr-legs. The thigh bone as a column: a shaft with a knob at each end, the force 3Mg of one
leg in a run pressing down on its top, and the cross-section A of the shaft drawn as a ring, for exr:scl-legs-program.
"""

import math

from phb.figlib import FULL, figure, tint

XB, Y0, Y1 = 1.5, 0.35, 2.2                # the axis of the bone, its bottom and its top on the page
D = 0.26                                   # the width of the shaft
KR = 0.2                                   # the knobs: 0.8 KR is the radius, KX the offset from the axis
KX = 0.1
XS, YS, RO = 3.6, 1.25, 0.55               # the centre and the outer radius of the cross-section
RI = 0.55 * RO

ALT = ("On the left, the thigh bone drawn upright as a column with two round knobs at each end. A down arrow "
       "marked 3Mg presses on its top. A dashed line cuts the shaft, and on the right its cross-section is a ring "
       "marked A.")


def outline():
    """The outline of the bone: a shaft of width D between two pairs of round knobs of radius r at Y0 + KR and Y1 - KR,
    each knob KX off the axis."""
    a, r = KX, 0.8 * KR
    yb, yt = Y0 + KR, Y1 - KR
    p1 = math.atan2(-math.sqrt(r * r - (D / 2 - a) ** 2), D / 2 - a)     # the right side of the shaft on the knob
    p2 = math.atan2(math.sqrt(r * r - a * a), -a)                         # the notch between the two knobs
    top = [(XB + a + r * math.cos(p1 + (p2 - p1) * k / 24), yt + r * math.sin(p1 + (p2 - p1) * k / 24))
           for k in range(25)]
    q1 = math.pi - p2
    top += [(XB - a + r * math.cos(q1 + (p2 - p1) * k / 24), yt + r * math.sin(q1 + (p2 - p1) * k / 24))
            for k in range(1, 25)]
    return top + [(x, yb + yt - y) for x, y in reversed(top)]


@figure("f1-07-exr-legs", size=(FULL, 3.1), alt=ALT)
def legs(c):
    c.path(outline(), color="ink", width=0.8, closed=True, fill=tint("ink", 0.85))
    c.arrow((XB, Y1 + 0.5), (XB, Y1), width=1.4, color="accent")
    c.label((XB, Y1 + 0.27), "3Mg", pos="right", gap=6)
    c.path([(XB - 0.35, YS), (XB + 0.35, YS)], color="ink", width=0.6, dash="dashed")
    c.path([(XB + 0.45, YS), (XS - RO - 0.12, YS)], color="ink", width=0.6, arrow="->")
    c.circle((XS, YS), RO, color="ink", width=0.8, fill=tint("accent", 0.55))
    c.circle((XS, YS), RI, color="ink", width=0.8, fill="white")
    c.label((XS + RO * math.cos(math.radians(40)), YS + RO * math.sin(math.radians(40))), "A",
            pos="above right", gap=3)
