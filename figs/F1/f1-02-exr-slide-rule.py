"""F1, Chapter 2, fig:oom-exr-slide-rule. The scales C and D of a slide rule, each a log scale from 1 to 10. The 1 of
C is set at the 2 of D, and the cursor is at the 3.5 of C, over the 7 of D.
"""

import math

from phb.figlib import FULL, figure, style

S = 3.7                                     # the length of each scale from 1 to 10, in inches
SHIFT = S * math.log10(2)
CUR = SHIFT + S * math.log10(3.5)
assert abs(CUR - S * math.log10(7)) < 1e-9

ALT = ("Two horizontal scales, one above the other, each with the numbers 1 to 10 spaced as logarithms, closer "
       "together toward 10, with short ticks between them. The numbers of the upper scale are above it, and those of "
       "the lower scale below it. The upper scale is marked C and the lower scale D. The "
       "upper scale is moved to the right, so that its 1 stands over the 2 of the lower scale. A vertical line, the "
       "cursor, crosses both scales at the 3.5 of the upper scale and is marked cursor.")


def scale(c, x0, y, up, name):
    """A log scale from 1 to 10 along y, with the ticks and the numbers above it (up) or below it."""
    c.path([(x0, y), (x0 + S, y)], color="ink", width=style.AXIS)
    s = 1 if up else -1
    for v in range(1, 11):
        x = x0 + S * math.log10(v)
        c.tick((x, y), (0, s), length=7)
        c.label((x, y + s * 0.1), str(v), pos="above" if up else "below", gap=1)
        if v < 10:
            for m in (range(1, 10) if v < 4 else (5,)):
                c.tick((x0 + S * math.log10(v + m / 10), y), (0, s), length=3, color="muted")
    c.text((x0 - 0.1, y + s * 0.1), name, pos="left")


@figure("f1-02-exr-slide-rule", size=(FULL, 1.3), alt=ALT)
def slide_rule(c):
    c.rounded_rect(SHIFT - 0.15, 0.0, SHIFT + S + 0.15, 0.45, 0.04, color="muted", width=0.5)
    c.rounded_rect(-0.15, -0.45, S + 0.15, -0.03, 0.04, color="muted", width=0.5)
    scale(c, SHIFT, 0.05, True, "C")
    scale(c, 0.0, -0.08, False, "D")
    c.path([(CUR, -0.2), (CUR, 0.6)], color="accent", width=0.8)   # it stops above the numbers of D
    c.text((CUR, 0.62), "cursor", pos="above", color="accent")
