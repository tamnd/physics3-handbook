"""S15, Chapter 4, fig:cen-lab-setup (lab:cen-track, sec:cen-track-lab). The set-up of the pendulum lab, not to scale.
(a) What the phone sees: a bob hangs from a pivot under a firm support, L = 1.000 m from the pivot to its centre (a
dashed string and an outline bob at rest), and is let go at 20 degrees (solid), its centre 0.342 m to the side of the
rest position. (b) Seen from above: the plane of the swing as a double arrow through the pivot, and the phone about
2 m away on the line square to that plane, with two thin dashed lines of view to the ends of the swing.
"""

import math

from _s15_04b import LAB_L, LAB_TH0, pendulum

from phb.figlib import figure, style
from phb.figlib import physics as ph

PIV = (0.0, 1.2)                         # the pivot, with the string drawn to the scale 1 unit = 1 m
SIDE = LAB_L * math.sin(math.radians(LAB_TH0))
assert f"{SIDE:.3f}" == "0.342"
YS = 1.0                                 # (b): the plane of the swing
YP = -0.55                               # (b): the phone

ALT = ("Two parts, not to scale. (a) What the phone sees: a hatched support at the top, with a pivot. A dashed "
       "string hangs straight down 1.000 m to an outline bob at rest, marked L = 1.000 m. A solid string at 20 "
       "degrees to the right holds the bob where you let go of it, 0.342 m to the side of the rest position. (b) "
       "Seen from above: a double arrow through the pivot shows the plane of the swing. A phone sits about 2 m "
       "away on a dashed line that meets the plane at a right angle, with two thin dashed lines from the phone to "
       "the ends of the swing. A double arrow at the side marks the distance of about 2 m.")


@figure("s15-04-lab-setup", size=(5.0, 2.0), panels=2, ratios=(1.15, 1), alt=ALT)
def lab_setup(a, b):
    a.caption = "what the phone sees"
    ph.ceiling(a, -0.55, 0.75, PIV[1])
    a.circle(PIV, 0.025, color="ink", width=style.CTRL, fill="ink")
    a.text((PIV[0] + 0.1, PIV[1] - 0.09), "pivot", pos="right")
    rest = pendulum(a, PIV, LAB_L, 0.0, dashed=True)
    bob = pendulum(a, PIV, LAB_L, LAB_TH0)
    a.arc(PIV, 0.38, 270, 270 + LAB_TH0, color="ink", width=style.CTRL)
    a.label((PIV[0] + 0.38 * math.sin(math.radians(LAB_TH0)) + 0.03, PIV[1] - 0.38 * math.cos(math.radians(LAB_TH0))),
            r"20^\circ", pos="right", gap=1)
    ph.dimension(a, rest, PIV, r"L = 1.000\,\mathrm{m}", offset=0.32)
    yd = rest[1] - 0.16
    a.path([(bob[0], bob[1] - 0.08), (bob[0], yd - 0.04)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (bob[0], yd), (rest[0], yd), r"0.342\,\mathrm{m}")
    a.text((bob[0] + 0.1, bob[1]), "let go here", pos="right")
    b.caption = "seen from above"
    a0, a1 = -0.6, 0.6
    b.path([(a0, YS), (a1, YS)], color="ink", width=style.CTRL, arrow="<->")
    b.circle((0.0, YS), 0.025, color="ink", width=style.CTRL, fill="ink")
    b.text((0.0, YS + 0.06), "plane of the swing", pos="above")
    b.path([(0.0, YP + 0.05), (0.0, YS)], color="muted", width=style.CONSTR, dash="dashed")
    s = 0.08
    b.path([(0.0, YS - s), (s, YS - s), (s, YS)], color="ink", width=style.CONSTR)
    for xe in (a0, a1):
        b.path([(0.0, YP + 0.05), (xe * 0.92, YS - 0.04)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([(-0.15, YP - 0.03), (0.15, YP - 0.03), (0.15, YP + 0.03), (-0.15, YP + 0.03)], color="ink",
           width=style.CTRL, closed=True, fill="ink")
    b.text((0.0, YP - 0.08), "phone", pos="below")
    ph.dimension(b, (0.85, YP), (0.85, YS), None, ext=False)
    b.text((0.9, (YP + YS) / 2), "about 2 m", pos="right")
