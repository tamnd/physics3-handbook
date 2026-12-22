"""A1, Chapter 6, fig:dst-parallax-triangle. The parallax of a star: the Sun, the orbit of the Earth, a near star and
the far stars behind it.

The baseline b is the radius of the orbit, 1 au, from the Sun to the Earth, square to the line from the Sun to the
star. The angle at the star between the line to the Sun and the line to the Earth is the parallax varpi, and
tan varpi = b / d. Seen from the Earth on the two sides of its orbit, six months apart, the near star sits at two
places among the far stars, 2 varpi apart. The drawing makes varpi about 7 degrees; the largest parallax of a star,
that of Proxima Centauri, is 0.77 arcseconds, so the figure is not to scale.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import FULL, figure, style

R = 0.55                                   # the radius of the orbit in the drawing
STAR = np.array([4.2, 0.0])
FAR_X = 6.0
E1, E2 = np.array([0.0, R]), np.array([0.0, -R])
VARPI = math.degrees(math.atan(R / STAR[0]))
assert 7 < VARPI < 8

ALT = ("The Sun at the left with the circular orbit of the Earth around it. The Earth is drawn at the top of the orbit "
       "and again at the bottom, six months later. A near star lies to the right on the line through the Sun, and a "
       "column of far stars stands further right. The lines from the two places of the Earth through the near star "
       "reach the far stars at two different places. The line from the Sun to the Earth at the top is the baseline b,"
       " square to the line from the Sun to the star, whose length is d. The small angle at the star between the "
       "line to the Sun and the line to the Earth is the parallax varpi. The figure is not to scale.")


def beyond(p, q, x: float):
    """The point at abscissa x on the line from p through q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    return p + (q - p) * (x - p[0]) / (q[0] - p[0])


@figure("a1-06-parallax-triangle", size=(FULL, 1.9), alt=ALT)
def parallax_triangle(c):
    c.circle((0.0, 0.0), R, color="muted", width=style.CONSTR, dash="dashed")
    k.sun(c, (0.0, 0.0), r=0.08, ray=0.05)
    c.text((-0.16, 0.0), "Sun", pos="left", gap=2, halo=True)
    for e, name, pos in ((E1, "Earth", "above"), (E2, "six months later", "below")):
        c.circle(e, 0.05, color="ink", width=style.VECTOR, fill="ink!35")
        c.text(e + (0, 0.06 if pos == "above" else -0.06), name, pos=pos, gap=2, halo=True)
    # the far stars, a column at the right
    rng = np.random.default_rng(6)
    for y in np.linspace(-1.05, 1.05, 9):
        c.point((FAR_X + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.06, 0.06)), color="ink", r=rng.uniform(1.0, 1.8))
    c.text((FAR_X, 1.1), "far stars", pos="above", gap=3)
    # the lines of sight, through the near star to the far stars
    for e in (E1, E2):
        far = beyond(e, STAR, FAR_X)
        c.path([e, STAR], color="accent", width=style.VECTOR)
        c.path([STAR, far], color="accent", width=style.CTRL, dash="dashed")
        c.circle(far, 0.06, color="accent", width=style.VECTOR)
    c.path([(0.0, 0.0), STAR], color="ink", width=style.CTRL)
    c.path([(0.0, 0.0), E1], color="ink", width=style.CURVE)
    c.right_angle((0.0, 0.0), STAR, E1)
    k.star(c, STAR, 1.0)
    c.text(STAR + (0, -0.06), "near star", pos="below", gap=3)
    c.angle(STAR, E1, (0.0, 0.0), label=r"\varpi", r=60)
    c.label((0.0, R / 2), "b", pos="left", gap=3)
    c.brace((STAR[0], -0.75), (0.0, -0.75), "d")
    c.path([STAR + (0, -0.25), STAR + (0, -0.8)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0.0, -R - 0.3), (0.0, -0.8)], color="muted", width=style.CONSTR, dash="dashed")
    c.brace((FAR_X + 0.25, beyond(E2, STAR, FAR_X)[1]), (FAR_X + 0.25, beyond(E1, STAR, FAR_X)[1]), r"2\varpi")
    c.path([(FAR_X + 0.75, 0.0), (FAR_X + 0.75, 0.01)], color=None)
    k.not_to_scale(c, (2.4, 1.0))
