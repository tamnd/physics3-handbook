"""F1, Chapter 2, fig:oom-exr-leaf-spots. (a) Rays of the Sun go through a gap in the leaves of a tree to the ground,
where they make a bright spot; (b) one spot seen from above, an ellipse 6.0 cm by 6.9 cm. Not to scale.
"""

import math

from phb.figlib import WIDE, figure, tint

H = 60.4                                  # the height of the Sun in degrees, from 6.0/6.9
assert abs(math.degrees(math.asin(6.0 / 6.9)) - H) < 0.05

ALT = ("Two panels. Panel a, not to scale: a tree with a round crown of leaves over the ground. A small gap in the "
       "crown is marked gap. Two rays come down from the upper left, cross at the gap and reach the ground to the "
       "right of the trunk, where the short bright stretch between them is marked spot. Panel b: a shaded ellipse seen from "
       "above, wider than it is tall, with a double arrow across it marked 6.9 cm and a double arrow up and down "
       "marked 6.0 cm.")


@figure("f1-02-exr-leaf-spots", size=(WIDE, 2.2), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def leaf_spots(a, b):
    a.path([(-0.3, 0), (3.0, 0)], color="ink", width=0.5)
    a.path([(0.9, 0), (0.9, 1.5)], color="ink", width=3.0)
    a.circle((0.9, 2.1), 0.85, color="ink", width=0.6, fill=tint("ink", 0.82))
    gap = (1.25, 2.1)
    a.circle(gap, 0.05, color="ink", width=0.4, fill="white")
    a.text((gap[0] - 0.07, gap[1]), "gap", pos="left")
    ends = []
    for e in (H - 4, H + 4):                 # rays from the two edges of the Sun, the angle not to scale
        t = math.radians(e)
        start = (gap[0] - 0.9 * math.cos(t), gap[1] + 0.9 * math.sin(t))
        end = (gap[0] + gap[1] / math.tan(t), 0.0)
        a.path([start, end], color="accent", width=0.6)
        ends.append(end[0])
    a.path([(min(ends), 0.01), (max(ends), 0.01)], color="accent", width=2.4)
    dx = max(ends) - gap[0]
    a.text((gap[0] + dx + 0.1, 0.02), "spot", pos="above right")
    a.caption = "the rays"
    # an ellipse 6.9 by 6.0, drawn as a polygon
    pts = [(0.69 * math.cos(u), 0.60 * math.sin(u)) for u in [i * 2 * math.pi / 96 for i in range(97)]]
    b.polygon(pts, fill=tint("accent", 0.8), color="accent", width=0.6)
    b.arrow((-0.69, 0), (0.69, 0), both=True, width=0.6)
    b.text((0, 0.02), "6.9 cm", pos="above")
    b.arrow((0.85, -0.6), (0.85, 0.6), both=True, width=0.6)
    b.text((0.88, 0), "6.0 cm", pos="right")
    b.caption = "a spot from above"
