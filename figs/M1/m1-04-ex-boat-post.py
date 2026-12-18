"""M1, Chapter 4, fig:ex-boat-post. The worked example of a mooring rope around a post, seen from above.

The post stands on the quay; the boat lies in the water to the right. The rope comes from the hand at the left, wraps
the post, and goes to the boat. The drawing shows three turns, the safe choice of the example (the least is 2.32 turns,
theta = ln(80)/0.30 = 14.6 rad); the turns are drawn as a spiral so that each one shows. The boat pulls with 4.0 kN and
the hand holds with 50 N; the arrows show the directions, not the sizes.
"""

import math

from _m1_04 import BODY, TENSION, add, polar, wall

from phb.figlib import WIDE, figure, style, tint

ROPE = tint("series2", 0.35)
R0, R1, TURNS = 0.72, 1.0, 3
THETA_MIN = math.log(4000 / 50) / 0.30
assert abs(THETA_MIN - 14.6) < 0.05 and abs(THETA_MIN / (2 * math.pi) - 2.32) < 0.005
assert abs(50 * math.exp(0.30 * 2 * math.pi * TURNS) - 14.3e3) < 0.1e3

ALT = ("A view from above. A round post stands on the quay, near its edge. A rope comes from the left, where a hand "
       "holds it with 50 newtons, wraps three times around the post, and goes to the right across the edge of the "
       "quay to a boat in the water, which pulls with 4.0 kilonewtons. A curved arrow around the post marks the angle "
       "theta of the wraps.")


@figure("m1-04-ex-boat-post", size=(WIDE, 1.9), alt=ALT)
def boat_post(c):
    c.circle((0, 0), 0.6, fill=BODY, color="ink", width=style.VECTOR)
    span = 2 * math.pi * TURNS
    pts = []
    for i in range(361):
        t = span * i / 360
        pts.append(polar(R0 + (R1 - R0) * t / span, -90 + math.degrees(t)))
    c.path(pts, color=ROPE, width=2.2, smooth=True)
    c.segment((-2.8, -R0), (0, -R0), color=ROPE, width=2.2)
    c.segment((0, -R1), (3.6, -R1), color=ROPE, width=2.2)
    c.arc((0, 0), 1.35, -80, 250, color="ink", width=style.CTRL, arrow="->")
    c.label(polar(1.35, 90), "\\theta", pos="above")

    wall(c, 2.0, -1.8, 1.6, side=-1)
    c.text((1.75, 1.45), "quay", pos="left", size="footnotesize")
    c.polygon([(3.6, -1.45), (5.3, -1.45), (6.0, -1.0), (5.3, -0.55), (3.6, -0.55)], fill=tint("series1", 0.8),
              color="ink", width=style.VECTOR)
    c.text((4.7, -0.55), "boat", pos="above", size="footnotesize")

    c.arrow((2.3, -R1 - 0.3), (3.4, -R1 - 0.3), color=TENSION, width=style.CURVE, label="4.0\\,\\mathrm{kN}",
            pos="below", at=0.5)
    c.arrow((-2.0, -R0 - 0.3), (-2.8, -R0 - 0.3), color=TENSION, width=style.CURVE, label="50\\,\\mathrm{N}",
            pos="below", at=0.5)
    c.text((-2.8, -R0), "hand", pos="left", size="footnotesize")
