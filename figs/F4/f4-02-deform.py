"""F4, Chapter 2, fig:ctr-deform. A closed path round 0 can shrink to a small circle; half circles that differ.

(a) The closed path r = 1.5 + 0.3 cos 3t (ink, counterclockwise), the circle of radius 0.5 (accent, clockwise) and two
cuts (dashed) along the rays at +-8 degrees, which join them into one closed path that leaves 0 (dot) outside.
The integrals of dz/z round the outer path and round the circle, both counterclockwise, are both 2 pi i (asserted from
sums along the paths). (b) The upper half of the unit circle (accent) and the lower half (ink), both run from -1 to
1 (arrows): their integrals of dz/z are -i pi and i pi (asserted), and the point 0 (dot) lies between them.
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts

from phb.figlib import WIDE, figure, style

T = np.linspace(0, 2 * math.pi, 721)
OUTER = (1.5 + 0.3 * np.cos(3 * T)) * np.exp(1j * T)
INNER = circle_pts(0, 0.5, 0, 2 * math.pi, 721)
UPPER = circle_pts(0, 1.0, math.pi, 0, 401)
LOWER = circle_pts(0, 1.0, -math.pi, 0, 401)
CUT = math.radians(8)


def integral(zs):
    mid = (zs[1:] + zs[:-1]) / 2
    return complex(np.sum(np.diff(zs) / mid))


assert abs(integral(OUTER) - 2j * math.pi) < 1e-4 and abs(integral(INNER) - 2j * math.pi) < 1e-4
assert abs(integral(UPPER) + 1j * math.pi) < 1e-4 and abs(integral(LOWER) - 1j * math.pi) < 1e-4

ALT = ("(a) A wavy closed path round the origin with three bulges, with arrows counterclockwise, and a small coloured "
       "circle round the origin with arrows clockwise. Two dashed straight cuts, close together, join the small "
       "circle to the wavy path along the positive x axis. (b) The unit circle cut into two halves, both with arrows "
       "from minus 1 to 1: the upper half in colour, the lower half dark, and a dot at the origin between them.")


@figure("f4-02-deform", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def deform(a, b):
    a.view(-1.9, 2.0, -1.8, 1.8)
    a.path(xy(OUTER), color="ink", width=style.CURVE)
    a.path(xy(INNER), color="accent", width=style.CURVE)
    for s in (1, -1):
        r1 = 1.5 + 0.3 * math.cos(3 * CUT)
        p, q = 0.5 * np.exp(1j * s * CUT), r1 * np.exp(1j * s * CUT)
        a.segment((p.real, p.imag), (q.real, q.imag), color="ink", width=style.VECTOR, dash="dashed")
    for t in (0.2, 0.55, 0.85):
        along(a, xy(OUTER), t, color="ink", width=style.CURVE)
    for t in (0.3, 0.8):
        along(a, xy(INNER[::-1]), t, color="accent", width=style.CURVE)
    a.point((0.0, 0.0), r=1.8)
    a.caption = "a path and a circle"

    b.view(-1.5, 1.6, -1.5, 1.5)
    zaxes(b, -1.3, 1.3, -1.3, 1.3, xticks=[-1, 1], yticks=[], xticklabels=["", ""])
    b.label((-1.0, 0.0), "-1", pos="below left", gap=3)      # outside the circle, which passes through -1 and 1
    b.label((1.0, 0.0), "1", pos="below right", gap=3)
    b.path(xy(UPPER), color="accent", width=style.CURVE)
    b.path(xy(LOWER), color="ink", width=style.CURVE)
    along(b, xy(UPPER), 0.5, color="accent", width=style.CURVE)
    along(b, xy(LOWER), 0.5, color="ink", width=style.CURVE)
    b.point((0.0, 0.0), r=1.8)
    b.caption = "two half circles"
