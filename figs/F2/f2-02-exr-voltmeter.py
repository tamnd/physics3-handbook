"""F2, Chapter 2, fig:ins-exr-voltmeter. The dial of the analogue voltmeter of @exr:ins-voltmeter.

The scale runs from 0 V to 10 V along an arc of 90 degrees, with a mark every 0.2 V (51 marks, asserted), a longer
mark every 1 V, and a number every 2 V. A mirror strip runs along the scale, inside the marks. The pointer stands at
6.44 V: between the marks for 6.4 V and 6.6 V, a fifth of a division above 6.4 V (asserted). A fifth of a division is
about a point on the page, so an inset magnifies the scale from 6 V to 7 V, five times.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

V_MAX, STEP = 10.0, 0.2
READ = 6.4 + STEP / 5
R = 2.0
MARKS = [round(STEP * k, 1) for k in range(round(V_MAX / STEP) + 1)]
assert len(MARKS) == 51 and MARKS[-1] == V_MAX
assert 6.4 < READ < 6.6 and round((READ - 6.4) / STEP, 2) == 0.2


def ang(v):
    return math.radians(135 - 90 * v / V_MAX)


def at(v, r):
    return np.array([r * math.cos(ang(v)), r * math.sin(ang(v))])


ALT = ("The dial of an analogue voltmeter, with a scale along an arc from 0 V on the left to 10 V on the right. Small "
       "marks every 0.2 V and longer marks every 1 V point to a pivot below the middle, and the numbers 0, 2, 4, 6, 8 "
       "and 10 stand above the marks. A grey mirror strip runs along the arc just inside the marks. The pointer runs "
       "from the pivot to the scale, between the marks for 6.4 V and 6.6 V, a fifth of a division above 6.4 V. The "
       "letter V is printed on the dial. On the right, an inset joined to the dial by two dashed lines magnifies the "
       "scale from 6 V to 7 V: its marks are every 0.2 V, with the numbers 6 and 7 at the ends, the mirror strip lies "
       "under them, and the pointer crosses the scale a fifth of the way from the mark for 6.4 V to that for 6.6 V.")


@figure("f2-02-exr-voltmeter", size=(WIDE, 2.1), alt=ALT)
def voltmeter(c):
    c.rounded_rect(-1.75, -0.35, 1.75, 2.45, 0.15, color="ink", width=style.VECTOR)
    vs = np.linspace(0, V_MAX, 91)
    c.path([at(v, R) for v in vs], color="ink", width=style.CTRL)
    strip = [at(v, R - 0.30) for v in vs] + [at(v, R - 0.40) for v in reversed(vs)]
    c.region(strip, color="muted", k=0.7)
    for v in MARKS:
        whole = abs(v - round(v)) < 1e-9
        c.segment(at(v, R), at(v, R - (0.22 if whole else 0.12)), color="ink", width=style.AXIS)
        if whole and round(v) % 2 == 0:
            c.label(at(v, R + 0.04), str(round(v)), pos=math.degrees(ang(v)), size="footnotesize", tick=True)
    c.label((0, 0.75), r"\mathrm{V}", pos="center")
    c.segment((0, 0), at(READ, R + 0.04), color="ink", width=style.CTRL)
    c.circle((0, 0), 0.07, color="ink", width=style.VECTOR, fill="white")
    # the inset: 6 V to 7 V, five times as large
    x0, x1, y0, y1 = 2.15, 4.25, 0.6, 1.9
    k = (x1 - x0 - 0.4) / 1.0

    def X(v):
        return x0 + 0.2 + (v - 6.0) * k

    yb = 1.35
    c.helper(at(6.0, R + 0.02), (x0, y1))
    c.helper(at(7.0, R - 0.45), (x0, y0))
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=style.CONSTR)
    c.segment((X(6.0), yb), (X(7.0), yb), color="ink", width=style.CTRL)
    c.region([(X(6.0), yb - 0.32), (X(7.0), yb - 0.32), (X(7.0), yb - 0.44), (X(6.0), yb - 0.44)], color="muted",
             k=0.7)
    for v in (6.0, 6.2, 6.4, 6.6, 6.8, 7.0):
        whole = v in (6.0, 7.0)
        c.segment((X(v), yb), (X(v), yb - (0.26 if whole else 0.15)), color="ink", width=style.AXIS)
    for v in (6, 7):
        c.label((X(v), yb + 0.02), str(v), pos="above", size="footnotesize", tick=True)
    c.segment((X(READ), y0 + 0.08), (X(READ), yb + 0.12), color="ink", width=style.CTRL)
