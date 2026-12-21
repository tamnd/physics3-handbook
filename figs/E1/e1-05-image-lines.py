"""E1, Chapter 5, fig:cap-image-lines. A charge q = +1 at the height a = 1 above a grounded metal plane y = 0, and
its image -q at y = -1. The field lines are those of the pair (_e1_05.trace), started at 16 equal angles round q.
Above the plane they are the real field, solid and in ink; below it they are the field of the image pair only,
dashed and grey, since in the metal the real field is zero. The minus signs on the plane are placed at equal steps
of the induced charge in the plane of the drawing: the line density of sigma across the plane is in proportion to
1/(x^2 + a^2)^(3/2), whose integral from 0 to x is x/(a^2 sqrt(x^2 + a^2)), so the signs sit at
x = a t/sqrt(1 - t^2) for t = (i + 1/2)/5."""

import math

import numpy as np
from _e1_05 import draw_line, trace

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A positive charge q at the height a above a horizontal metal plane. Its field lines leave it in all "
       "directions; the ones that go up curve round and come down, and all of them end on the plane at right "
       "angles. Minus signs on the plane are closest together directly below the charge. Below the plane, inside the "
       "tinted metal, a dashed image charge minus q sits at the depth a, and the field lines go on to it as dashed "
       "grey curves.")

A = 1.0
CHARGES = [(1.0, (0.0, A)), (-1.0, (0.0, -A))]
BOX = (-3.2, 3.2, -1.9, 2.8)


def field(x, y):
    return ph.field_at(CHARGES, (x, y))


@figure("e1-05-image-lines", size=(WIDE, 3.0), alt=ALT)
def image_lines(c):
    c.view(*BOX)
    c.region([(BOX[0], 0), (BOX[1], 0), (BOX[1], BOX[2]), (BOX[0], BOX[2])], color="muted", k=0.88)
    for k in range(16):
        t = 2 * math.pi * (k + 0.5) / 16
        p0 = (0.15 * math.cos(t), A + 0.15 * math.sin(t))
        pts = trace(field, p0, 1.0, (-12, 12, -12, 12), h=0.03, nmax=4000,
                    stop=lambda x, y: math.hypot(x, y + A) < 0.15)
        above = pts[pts[:, 1] >= 0]
        below = pts[pts[:, 1] <= 0]
        inb = (above[:, 0] >= BOX[0]) & (above[:, 0] <= BOX[1]) & (above[:, 1] <= BOX[3])
        # the part above the plane, cut where it leaves the box
        cut = np.argmin(inb) if not inb.all() else len(above)
        if cut > 2:
            draw_line(c, above[:cut], head=0.5 if cut == len(above) else 0.6)
        rest = above[cut:]
        back = rest[(rest[:, 0] >= BOX[0]) & (rest[:, 0] <= BOX[1]) & (rest[:, 1] <= BOX[3])]
        if len(back) > 2:
            draw_line(c, back, head=0.5)
        inbelow = below[(below[:, 0] >= BOX[0]) & (below[:, 0] <= BOX[1]) & (below[:, 1] >= BOX[2])]
        if len(inbelow) > 2:
            draw_line(c, inbelow, color="muted", dash="dashed", head=None)
    c.path([(BOX[0], 0), (BOX[1], 0)], color="ink", width=1.4)
    for i in range(5):
        t = (i + 0.5) / 5
        x = A * t / math.sqrt(1 - t * t)
        for s in (1, -1):
            c.label((s * x, 0.0), "-", pos="below", gap=1.5, size="footnotesize")
    ph.charge(c, (0.0, A), 1.0, r=0.13)
    c.label((0.40, A + 0.38), "q", pos="center", color="accent", halo=True)   # in the gap between two lines
    c.circle((0.0, -A), 0.13, color="muted", width=0.8, dash="dashed", fill="white")
    c.label((0.0, -A), "-", pos="center", gap=0, color="mutedtext", size="footnotesize", tick=True)
    c.label((0.64, -A), "-q", pos="center", color="mutedtext", halo=True)     # in the gap between two lines
    ph.dimension(c, (-0.46, 0.0), (-0.46, A))
    ph.dimension(c, (-0.46, -A), (-0.46, 0.0))
    c.label((-0.46, 0.3 * A), r"a", pos="left", halo=True)
    c.label((-0.46, -0.3 * A), r"a", pos="left", halo=True)
    c.text((BOX[1] - 0.1, -1.6), "metal", pos="left", color="mutedtext", halo=True)
