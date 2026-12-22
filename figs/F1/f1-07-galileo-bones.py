"""F1, Chapter 7, fig:scl-galileo-bones. Galileo's two bones, redrawn, with the scaled copy between them. Left: a
small bone of length L (between the centres of its ends) and shaft diameter d. Middle: the same bone 3 times larger
in each length. Right: a bone 3 times longer whose diameter grows as L^(3/2) (eq:scl-bone), 3^(3/2) = GALILEO_BONE
times d, so that it carries 27 times the weight at the same stress.
"""

import math

from phb.figlib import FULL, figure, tint

from _f1_07 import GALILEO_BONE

S = 0.6                                    # the page length of the small bone
D = 0.15                                   # the page diameter of the small bone
YB = 0.75                                  # the centre of the lower end of each bone
A, R = 0.35, 0.40                          # the offset and the radius of the knobs, in units of d
BONES = [(0.8, S, D, "L", "d"), (2.3, 3 * S, 3 * D, "3L", "3d"),
         (4.0, 3 * S, GALILEO_BONE * D, "3L", f"{GALILEO_BONE:.1f}d")]

ALT = ("Three bones stand side by side, each a shaft with two round knobs at each end. The left bone is short and "
       "thin, with its length marked L and its thickness d. The middle bone has the same shape, marked 3L and 3d. "
       "The right bone is as long as the middle one, marked 3L, but much thicker, marked 5.2d.")


def outline(cx, L, d):
    """The outline of a bone: a shaft of width d between the centres yb and yb + L of two pairs of knobs."""
    a, r = A * d, R * d
    yt = YB + L
    p1 = math.atan2(-math.sqrt(r * r - (d / 2 - a) ** 2), d / 2 - a)      # the right side of the shaft on the knob
    p2 = math.atan2(math.sqrt(r * r - a * a), -a)                          # the notch between the two knobs
    top = []
    for k in range(25):
        t = p1 + (p2 - p1) * k / 24
        top.append((cx + a + r * math.cos(t), yt + r * math.sin(t)))
    q1, q2 = math.pi - p2, math.pi - p2 + (p2 - p1)                      # the left knob, the mirror image
    for k in range(1, 25):
        t = q1 + (q2 - q1) * k / 24
        top.append((cx - a + r * math.cos(t), yt + r * math.sin(t)))
    ym = YB + L / 2
    bottom = [(x, 2 * ym - y) for x, y in reversed(top)]
    return top + bottom


@figure("f1-07-galileo-bones", size=(FULL, 3.1), alt=ALT)
def bones(c):
    for cx, L, d, lab_l, lab_d in BONES:
        c.path(outline(cx, L, d), color="ink", width=0.8, closed=True, fill=tint("ink", 0.85))
        xl = cx - (A + R) * d - 0.15
        c.arrow((xl, YB), (xl, YB + L), both=True, width=0.5)
        c.label((xl, YB + L / 2), lab_l, pos="left", gap=3)
        yd = YB - R * d - 0.14
        c.arrow((cx - d / 2, yd), (cx + d / 2, yd), both=True, width=0.5)
        c.label((cx, yd), lab_d, pos="below", gap=3)
