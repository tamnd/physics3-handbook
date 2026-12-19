"""E1, Chapter 10, fig:far-curl-e. Two kinds of electric field.

(a) The field of a charge +q and a charge -q at rest, with lines computed by ph.field_lines: they start on +q and
end on -q, and the work round any closed path (dashed) is zero. (b) The induced field round a region where B, out
of the page, grows: closed circles that go round clockwise (as in fig:far-solenoid-e), with the same dashed path.
The work round each circle is not zero, since E points along the circle all the way.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph
from _e1_10 import out_of_page

BOX = (-2.3, 2.3, -1.55, 1.55)
CHARGES = [(1, (-1.0, 0.0)), (-1, (1.0, 0.0))]
RB = 0.55                       # the radius of the region where B changes
CIRCLES = (0.85, 1.2, 1.5)
PATH_C, PATH_A, PATH_B = (0.0, 0.75), 0.75, 0.38    # the dashed closed path: an ellipse


def ellipse(center, a, b, n=120):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([center[0] + a * np.cos(t), center[1] + b * np.sin(t)], axis=1)


# the work of a circulating field round a circle of radius r is E 2 pi r, not zero; of a field of charges it is zero
def _work(field, pts):
    d = np.roll(pts, -1, axis=0) - pts
    mid = pts + 0.5 * d
    return float(sum(np.dot(field(p), q) for p, q in zip(mid, d, strict=True)))


def _coulomb(p):
    e = np.zeros(2)
    for q, s in CHARGES:
        r = p - np.asarray(s)
        e += q * r / np.hypot(*r) ** 3
    return e


assert abs(_work(_coulomb, ellipse(PATH_C, PATH_A, PATH_B, 2000))) < 1e-3
assert _work(lambda p: np.array([p[1], -p[0]]), ellipse((0, 0), 1.2, 1.2, 2000)) < -1     # clockwise: not zero

ALT = ("Two panels. (a) A positive and a negative charge, with field lines that start on the positive charge and end "
       "on the negative one, and a dashed closed path. (b) A small disc with dots for a field out of the page that "
       "changes, and three closed circles of field round it with arrows clockwise. The same dashed closed path is "
       "drawn above the disc.")


@figure("e1-10-curl-e", size=(FULL, 2.3), panels=2, alt=ALT)
def curl_e(a, b):
    ph.field_lines(a, CHARGES, n=12, box=BOX)
    a.path(ellipse(PATH_C, PATH_A, PATH_B), color="muted", width=style.CTRL, dash="dashed", closed=True)
    a.caption = "charges at rest"

    b.circle((0, 0), RB, color="accent", width=style.VECTOR, fill=tint("accent", 0.9))
    out_of_page(b, (0, 0))
    for k in range(4):
        t = math.radians(45 + 90 * k)
        out_of_page(b, (0.32 * math.cos(t), 0.32 * math.sin(t)))
    b.label((RB * 0.72, -RB * 0.72), r"\mathbf{B}", pos="below right", color="accent", gap=1)
    for i, r in enumerate(CIRCLES):
        b.circle((0, 0), r, color="ink", width=style.VECTOR)
        for k in range(4):
            t = math.radians(15 * i + 90 * k)
            p = np.array([r * math.cos(t), r * math.sin(t)])
            u = np.array([math.sin(t), -math.cos(t)]) * 1e-3           # clockwise
            b.path([p - u, p + u], color="ink", width=style.VECTOR, arrow="->")
    b.label((CIRCLES[-1] * math.cos(math.radians(-60)), CIRCLES[-1] * math.sin(math.radians(-60))), r"\mathbf{E}",
            pos="below right")
    b.path(ellipse(PATH_C, PATH_A, PATH_B), color="muted", width=style.CTRL, dash="dashed", closed=True)
    b.path([(BOX[0], BOX[2]), (BOX[1], BOX[3])], color=None)        # the same frame as (a)
    b.caption = "B changes"
