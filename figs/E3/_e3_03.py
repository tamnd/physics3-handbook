"""E3, Chapter 3: the shared models and numbers of the figures of Lenses and mirrors.

The signs are those of the text: light goes from left to right, s_o > 0 for a real object on the left, s_i > 0 for a
real image on the right of a lens or in front of a mirror, f > 0 for a converging lens or a concave mirror, and R > 0
when the centre of curvature lies to the right of the surface.

- thin_image(so, f) and magnification(so, si): eq:lns-thin-lens and eq:lns-magnification;
- surface_image(so, n1, n2, R): eq:lns-surface;
- refract(d, nrm, n1, n2): Snell's law for unit vectors (None past the critical angle);
- cross_axis(h, R, n): where a ray parallel to the axis at the height h crosses the axis after one glass surface
  of radius R (fig:lns-paraxial), exact by Snell's law;
- ball_ray(h, D, n): the exact path of a parallel ray through a ball (fig:lns-ball);
- lens(c, x, half, ...): the outline of a thin lens; obj(c, x, h, ...): an object or image arrow.
The numbers of the text are asserted.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_02 import N_GLASS, N_WATER, W, glass, mark, ray, unit, water  # noqa: F401


def thin_image(so, f):
    """The image distance of a thin lens or a mirror (eq:lns-thin-lens, eq:lns-mirror)."""
    return 1.0 / (1.0 / f - 1.0 / so)


def magnification(so, si):
    return -si / so


def surface_image(so, n1, n2, R):
    """The image distance of one spherical surface (eq:lns-surface)."""
    return n2 / ((n2 - n1) / R - n1 / so)


def refract(d, nrm, n1, n2):
    """The direction after Snell's law; d is the unit direction, nrm the unit normal against d."""
    d, nrm = np.asarray(d, float), np.asarray(nrm, float)
    cos1 = -float(np.dot(nrm, d))
    if cos1 < 0:
        nrm, cos1 = -nrm, -cos1
    r = n1 / n2
    k = 1 - r * r * (1 - cos1 * cos1)
    if k < 0:
        return None
    return r * d + (r * cos1 - math.sqrt(k)) * nrm


def hit_sphere(p, d, centre, R, far=False):
    """The point where the ray p + t d meets the sphere of radius |R| about centre (the nearer one, or the far one)."""
    p, d, centre = (np.asarray(z, float) for z in (p, d, centre))
    oc = p - centre
    b = float(np.dot(oc, d))
    cc = float(np.dot(oc, oc)) - R * R
    disc = b * b - cc
    if disc < 0:
        return None
    t = -b + math.sqrt(disc) if far else -b - math.sqrt(disc)
    return p + t * d


def cross_axis(h, R=10.0, n=N_GLASS):
    """The distance from the vertex at which a parallel ray at the height h crosses the axis after a convex glass
    surface of radius R (centre at x = R, vertex at x = 0)."""
    centre = np.array([R, 0.0])
    q = hit_sphere((-1.0, h), (1.0, 0.0), centre, R)
    d = refract((1.0, 0.0), (q - centre) / R, 1.0, n)
    return float(q[0] - q[1] * d[0] / d[1])


L0 = N_GLASS * 10.0 / (N_GLASS - 1)
assert round(L0, 1) == 29.2
assert round(L0 - cross_axis(3.0), 2) == 0.58 and round(L0 - cross_axis(5.0), 2) == 1.67
assert round(math.degrees(math.asin(3.0 / 10.0)), 1) == 17.5


def ball_ray(h, D=10.0, n=N_GLASS, x0=-8.0, x1=12.0):
    """The points of a ray parallel to the axis at the height h through a ball of diameter D centred at the origin:
    the start at x0, the two points on the surface, and the end at x = x1 (or None if it does not leave)."""
    R = D / 2
    p0 = np.array([x0, h])
    q1 = hit_sphere(p0, (1.0, 0.0), (0.0, 0.0), R)
    d1 = refract((1.0, 0.0), q1 / R, 1.0, n)
    q2 = hit_sphere(q1, d1, (0.0, 0.0), R, far=True)
    d2 = refract(d1, -q2 / R, n, 1.0)
    end = q2 + (x1 - q2[0]) / d2[0] * d2
    return [p0, q1, q2, end]


BALL_D = 10.0
BALL_S1 = N_GLASS * 5.0 / (N_GLASS - 1)
BALL_BFL = surface_image(-(BALL_S1 - BALL_D), N_GLASS, 1.0, -5.0)
BALL_EFL = N_GLASS * BALL_D / (4 * (N_GLASS - 1))
assert round(BALL_S1, 2) == 14.62 and round(BALL_BFL, 2) == 2.31 and round(BALL_EFL, 2) == 7.31
assert abs(BALL_EFL - (BALL_D / 2 + BALL_BFL)) < 1e-12

# The thin lens of ex:lns-plano-convex, the phone of ex:lns-phone and the projector of ex:lns-projector.
assert round(50 / 0.52, 1) == 96.2 and round(1 / (0.52 * 2 / 50), 1) == 48.1
PHONE_F, PHONE_SO, PHONE_H = 4.25, 3000.0, 1750.0
PHONE_SI = thin_image(PHONE_SO, PHONE_F)
PHONE_M = magnification(PHONE_SO, PHONE_SI)
assert round(PHONE_SI, 4) == 4.2560 and round(PHONE_M * 1e3, 3) == -1.419 and round(PHONE_H * PHONE_M, 2) == -2.48
PROJ_F, PROJ_SI = 100.0, 3000.0
PROJ_SO = 1 / (1 / PROJ_F - 1 / PROJ_SI)
assert round(PROJ_SO, 1) == 103.4 and round(magnification(PROJ_SO, PROJ_SI), 1) == -29.0
# fig:lns-real-virtual: f = 100 mm, objects at 150 and 60 mm.
assert round(thin_image(150.0, 100.0), 6) == 300.0 and round(thin_image(60.0, 100.0), 6) == -150.0
# The shaving mirror and the car mirror (eq:lns-mirror).
assert round(thin_image(0.15, 0.25), 3) == -0.375 and round(magnification(0.15, thin_image(0.15, 0.25)), 2) == 2.5
CAR_SI = thin_image(10.0, -0.60)
assert round(CAR_SI, 3) == -0.566 and round(magnification(10.0, CAR_SI), 4) == 0.0566
assert round((1.0 - CAR_SI) / magnification(10.0, CAR_SI), 1) == 27.7


# ---------------------------------------------------------------------------------------------- drawing helpers
def lens(c, x, half, kind="convex", bulge=None, label=None):
    """The outline of a thin lens at x, of half-height `half`, tinted as glass. A convex lens is thicker in the
    middle; a concave lens is thinner in the middle."""
    from phb.figlib import style
    b = 0.12 * half if bulge is None else bulge
    ys = np.linspace(-half, half, 41)
    if kind == "convex":
        right = [(x + b * (1 - (y / half) ** 2) + 0.02 * half, y) for y in ys]
        left = [(x - b * (1 - (y / half) ** 2) - 0.02 * half, y) for y in ys[::-1]]
    else:
        right = [(x + 0.03 * half + b * (y / half) ** 2, y) for y in ys]
        left = [(x - 0.03 * half - b * (y / half) ** 2, y) for y in ys[::-1]]
    pts = right + left
    glass(c, pts)
    c.polygon(pts, color="ink", width=style.VECTOR)
    if label:
        c.label((x, half), label, pos="above")


def obj(c, x, h, label=None, pos="auto", virtual=False, color="ink"):
    """An upright or inverted arrow from the axis at x to the height h: an object, or an image (dashed if virtual)."""
    from phb.figlib import style
    c.arrow((x, 0.0), (x, h), color=color, width=style.VECTOR, dash="dashed" if virtual else "solid")
    if label:
        c.label((x, h), label, pos=pos)


def axis(c, x0, x1):
    from phb.figlib import style
    c.segment((x0, 0.0), (x1, 0.0), color="muted", width=style.CTRL, dash="dash dot")
