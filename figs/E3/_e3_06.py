"""E3, Chapter 6, part 1: the shared models, numbers and drawings of the figures of The Fresnel equations.

The conventions of the text (sec:frs-boundary), as drawn on the page: the boundary is a horizontal line, material 1
(index n1, where the light comes from) lies above it and material 2 below. The x axis points right along the surface
and z points down into material 2, so y points out of the page. Angles are measured from the normal. In page vectors
(right, up) the incident wave goes along (sin t1, -cos t1), the reflected wave along (sin t1, cos t1) and the
transmitted wave along (sin t2, -cos t2).

- fresnel(t1, n1, n2): r_s, t_s, r_p, t_p from eq:frs-s and eq:frs-p (t1 in degrees), or None past the critical angle;
- reflectance(t1, n1, n2): R_s and R_p, R = r^2 (eq:frs-rt); transmittance(...): T = (n2 cos t2 / n1 cos t1) t^2;
- snell(t1, n1, n2): the angle of refraction in degrees, or None past the critical angle;
- N_GLASS = 1.5168 and N_WATER = 1.3334, the glass and the water of the chapter. The numbers of the text are asserted:
  for glass r = -0.20534, t = 0.79466, R = 0.04216 at normal incidence, Brewster's angle 56.604 degrees, the critical
  angle 41.245 degrees from glass into air and the zero of r_p inside the glass at 33.396 degrees; at the critical
  angle r_s = 1, r_p = -1, t_s = 2 and t_p = 2 n = 3.0336; at 85 degrees R_s = 0.73684 and R_p = 0.49236. For water
  R = 0.02042 at normal incidence, Brewster's angle 53.131 degrees, and at 60 degrees R_s = 0.11522, R_p = 0.00431.
- dot_out(c, p), cross_in(c, p): the marks of a direction out of the page (a circle with a dot) and into it (a circle
  with a cross); eye(c, p, d): a small eye at p that looks along d; lamp(c, p): a small lamp, a bulb on a base.
- zigzag(xs, ns, alpha, turns, x_end): the bounces of a slightly slanted beam between parallel vertical surfaces at
  xs (a side view of sheets of glass), with index ns[i] between xs[i] and xs[i + 1] and air outside. The beam enters
  at (xs[0], 0) going right and down at alpha degrees from the normal; it refracts at every surface by Snell's law and
  turns back at each surface listed in turns, and leaves the outer surface to end at x = x_end. The points of the path.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_05 import W, mark, unit  # noqa: F401
from _e3_02 import ray  # noqa: F401

N_GLASS = 1.5168
N_WATER = 1.3334


def snell(t1, n1=1.0, n2=N_GLASS):
    s = n1 * math.sin(math.radians(t1)) / n2
    if abs(s) > 1 + 1e-15:
        return None
    return math.degrees(math.asin(min(1.0, s)))


def fresnel(t1, n1=1.0, n2=N_GLASS):
    """The coefficients (r_s, t_s, r_p, t_p) at the angle of incidence t1 degrees, eq:frs-s and eq:frs-p."""
    t2 = snell(t1, n1, n2)
    if t2 is None:
        return None
    c1, c2 = math.cos(math.radians(t1)), math.cos(math.radians(t2))
    rs = (n1 * c1 - n2 * c2) / (n1 * c1 + n2 * c2)
    ts = 2 * n1 * c1 / (n1 * c1 + n2 * c2)
    rp = (n1 * c2 - n2 * c1) / (n1 * c2 + n2 * c1)
    tp = 2 * n1 * c1 / (n1 * c2 + n2 * c1)
    return rs, ts, rp, tp


def reflectance(t1, n1=1.0, n2=N_GLASS):
    rs, _, rp, _ = fresnel(t1, n1, n2)
    return rs * rs, rp * rp


def transmittance(t1, n1=1.0, n2=N_GLASS):
    _, ts, _, tp = fresnel(t1, n1, n2)
    t2 = snell(t1, n1, n2)
    k = n2 * math.cos(math.radians(t2)) / (n1 * math.cos(math.radians(t1)))
    return k * ts * ts, k * tp * tp


# ---------------------------------------------------------------------------------------------- numbers of the text
_rs0, _ts0, _rp0, _tp0 = fresnel(0.0)
assert round(_rs0, 5) == -0.20534 and round(_ts0, 5) == 0.79466 and abs(_rp0 - _rs0) < 1e-15
assert round(_rs0 ** 2, 5) == 0.04216
BREWSTER = math.degrees(math.atan(N_GLASS))
CRITICAL = math.degrees(math.asin(1 / N_GLASS))
ZERO_IN = math.degrees(math.atan(1 / N_GLASS))
assert round(BREWSTER, 3) == 56.604 and round(CRITICAL, 3) == 41.245 and round(ZERO_IN, 3) == 33.396
assert abs(fresnel(BREWSTER)[2]) < 1e-12 and abs(fresnel(ZERO_IN, N_GLASS, 1.0)[2]) < 1e-12
_c = fresnel(CRITICAL, N_GLASS, 1.0)
assert abs(_c[0] - 1) < 1e-6 and abs(_c[2] + 1) < 1e-6 and abs(_c[1] - 2) < 1e-6
assert abs(_c[3] - 2 * N_GLASS) < 1e-6 and round(_c[3], 4) == 3.0336
assert [round(v, 5) for v in reflectance(85.0)] == [0.73684, 0.49236]
BREWSTER_W = math.degrees(math.atan(N_WATER))
assert round(BREWSTER_W, 3) == 53.131 and round(reflectance(0.0, 1.0, N_WATER)[0], 5) == 0.02042
assert [round(v, 5) for v in reflectance(60.0, 1.0, N_WATER)] == [0.11522, 0.00431]
# energy is conserved: R + T = 1 for both polarizations, at a few angles each way
for _t in (0.0, 20.0, 50.0, 80.0):
    for _R, _T in zip(reflectance(_t), transmittance(_t), strict=True):
        assert abs(_R + _T - 1) < 1e-12
for _t in (0.0, 20.0, 40.0):
    for _R, _T in zip(reflectance(_t, N_GLASS, 1.0), transmittance(_t, N_GLASS, 1.0), strict=True):
        assert abs(_R + _T - 1) < 1e-12


# ---------------------------------------------------------------------------------------------- directions
def k_inc(t1):
    """The page direction of the incident wave: down and to the right at t1 degrees from the normal."""
    return np.array([math.sin(math.radians(t1)), -math.cos(math.radians(t1))])


def k_ref(t1):
    return np.array([math.sin(math.radians(t1)), math.cos(math.radians(t1))])


def k_tra(t2):
    return np.array([math.sin(math.radians(t2)), -math.cos(math.radians(t2))])


# ---------------------------------------------------------------------------------------------- drawings
def dot_out(c, p, r=0.07, color="ink", width=None):
    """The mark of a direction out of the page: a circle with a dot, radius r in drawing units."""
    from phb.figlib import style
    c.circle(p, r, color=color, width=style.VECTOR if width is None else width, fill="white")
    c.point(p, r=1.2, color=color)


def cross_in(c, p, r=0.07, color="ink", width=None):
    """The mark of a direction into the page: a circle with a cross."""
    from phb.figlib import style
    w = style.VECTOR if width is None else width
    c.circle(p, r, color=color, width=w, fill="white")
    p = np.asarray(p, float)
    a = r / math.sqrt(2)
    c.segment(p + (-a, -a), p + (a, a), color=color, width=w)
    c.segment(p + (-a, a), p + (a, -a), color=color, width=w)


def eye(c, p, d, s=0.24):
    """A small eye at p (page), looking along the page direction d."""
    from phb.figlib import style
    d = np.asarray(d, float) / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    p = np.asarray(p, float)
    ts = np.linspace(-1, 1, 25)
    upper = [p + s * (t * d + 0.55 * (1 - t * t) * n) for t in ts]
    lower = [p + s * (t * d - 0.55 * (1 - t * t) * n) for t in ts[::-1]]
    c.path(upper + lower, color="ink", width=style.VECTOR, closed=True, fill="white")
    c.circle(p + 0.25 * s * d, 0.33 * s, color="ink", width=style.CTRL, fill="ink!70")


def lamp(c, p, s=0.16, up=(0.0, 1.0), dash="solid", fill="accent!25"):
    """A small lamp: a round bulb of radius s at p on a short base on the side away from `up`."""
    from phb.figlib import style
    p = np.asarray(p, float)
    u = np.asarray(up, float) / np.linalg.norm(up)
    v = np.array([u[1], -u[0]])
    b0 = p - 0.85 * s * u
    base = [b0 + 0.45 * s * v, b0 - 0.45 * s * v, b0 - 0.45 * s * v - 0.55 * s * u, b0 + 0.45 * s * v - 0.55 * s * u]
    c.path(base, color="ink", width=style.CTRL, closed=True, fill="muted!45", dash=dash)
    c.circle(p, s, color="ink", width=style.VECTOR, fill=fill, dash=dash)


def zigzag(xs, ns, alpha, turns, x_end):
    """The path of a beam that enters at (xs[0], 0), turns at the surfaces turns[1:] and ends at x = x_end."""
    tans = [math.tan(math.radians(snell(alpha, 1.0, n))) for n in ns]
    pts = [np.array([xs[0], 0.0])]
    for a, b in zip(turns[:-1], turns[1:]):
        step = 1 if b > a else -1
        for i in range(a, b, step):
            j = min(i, i + step)                  # the layer between surfaces i and i + step
            dx = xs[i + step] - xs[i]
            pts.append(pts[-1] + (dx, -abs(dx) * tans[j]))
            pts[-1] = np.array([xs[i + step], pts[-1][1]])
    dx = x_end - pts[-1][0]
    pts.append(pts[-1] + (dx, -abs(dx) * math.tan(math.radians(alpha))))
    return pts
