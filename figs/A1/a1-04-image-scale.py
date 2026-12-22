"""A1, Chapter 4, fig:tel-image-scale. The image scale at the focal plane, not to scale.

Two stars: one on the axis and one at the angle theta from it. The light of each is a bundle of parallel rays; a
thin lens of focal length f brings each bundle to a point of the focal plane. The ray through the centre of the lens
goes straight on, so the image of the second star is at the distance s = f tan(theta), close to f theta, from the
axis (@eq:tel-image-scale). The angle is drawn at 8 degrees, far larger than for real stars.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

F = 4.0
TH = math.radians(8.0)
S = F * math.tan(TH)
YS = (0.7, 0.0, -0.7)

ALT = ("A ray diagram, not to scale. A convex lens on the left and the focal plane on the right, a focal length f "
       "behind it. Parallel rays from a star on the axis meet on the axis at the focal plane. Parallel rays from a "
       "second star, at the angle theta above the axis, meet at a point below the axis, at the distance s from it. "
       "The ray through the centre of the lens goes straight on.")


@figure("a1-04-image-scale", size=(WIDE, 1.9), alt=ALT)
def image_scale(c):
    h = 1.0
    ys = np.linspace(-h, h, 41)
    c.path([(0.1 * (1 - (y / h) ** 2), y) for y in ys] + [(-0.1 * (1 - (y / h) ** 2), y) for y in ys[::-1]],
           color="ink", width=0.6, closed=True, fill=tint("muted", 0.8))
    c.segment((-1.6, 0), (F + 0.4, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((F, -h), (F, 0.8 * h), color="ink", width=0.8)
    c.text((F, 0.8 * h), "focal plane", pos="above", gap=2)
    u = np.array([math.cos(TH), -math.sin(TH)])
    img = np.array([F, -S])
    for y0 in YS:
        c.path([(-1.5, y0), (0, y0), (F, 0)], color="ink", width=0.6)
        start = np.array([0, y0]) - 1.5 / math.cos(TH) * u
        c.path([start, (0, y0), img], color="accent", width=0.6, dash="dashed" if y0 else "solid")
    c.angle((0, 0), -u, (-1.0, 0), r"\theta", r=40)
    ph.dimension(c, (F + 0.25, 0), (F + 0.25, -S), None)
    c.label((F + 0.25, -S / 2), "s", pos="right", gap=2)
    ph.dimension(c, (0, -1.25), (F, -1.25), None)
    c.label((F / 2, -1.25), "f", pos="below", gap=2)
    c.point((F, 0), r=1.6)
    c.point(img, r=1.6, color="accent")
    c.text((-1.6, -1.25), "not to scale", pos="right", color="muted")
