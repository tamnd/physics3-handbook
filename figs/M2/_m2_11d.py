"""Shared helpers of M2 Chapter 11, sections 11.1 and 11.2 (worker D): Bessel functions and their zeros from the
power series, the modes of a rectangular and of a circular membrane, the sign shading of a mode seen from above, and
a shaded surface in space drawn back to front.

Conventions, as in the text: a rectangle 0 < x < L_x, 0 < y < L_y with fixed edges has the modes
sin(m pi x/L_x) sin(n pi y/L_y), m, n = 1, 2, ...; a circle of radius R with a fixed rim has the modes
J_m(j_mn r/R) cos(m theta), with m nodal diameters and n nodal circles, the rim counted.
"""

import math

import numpy as np

from phb.figlib import tint

# the zeros that the text prints in its table
TABLE = {(0, 1): 2.405, (1, 1): 3.832, (2, 1): 5.136, (0, 2): 5.520, (3, 1): 6.380, (1, 2): 7.016}


def bessel_j(m: int, x, terms: int = 60):
    """J_m(x) from its power series, the sum over k of (-1)^k (x/2)^(2k+m) / (k! (k+m)!). Good to 1e-12 for x < 20."""
    x = np.asarray(x, dtype=float)
    s = np.zeros_like(x)
    term = (x / 2) ** m / math.factorial(m)
    for k in range(terms):
        s = s + term
        term = -term * (x / 2) ** 2 / ((k + 1) * (k + 1 + m))
    return s


def bessel_zeros(m: int, count: int) -> list[float]:
    """The first `count` positive zeros of J_m, by a scan in steps of 0.01 and bisection."""
    out, x, f0 = [], 0.3, float(bessel_j(m, 0.3))
    while len(out) < count:
        x1 = x + 0.01
        f1 = float(bessel_j(m, x1))
        if f0 * f1 < 0:
            a, b = x, x1
            for _ in range(60):
                c = 0.5 * (a + b)
                if float(bessel_j(m, a)) * float(bessel_j(m, c)) <= 0:
                    b = c
                else:
                    a = c
            out.append(0.5 * (a + b))
        x, f0 = x1, f1
    return out


ZEROS = {(m, n + 1): z for m in range(8) for n, z in enumerate(bessel_zeros(m, 4))}
for _k, _v in TABLE.items():          # the printed table agrees with the series to the printed digits
    assert abs(ZEROS[_k] - _v) < 5e-4, (_k, ZEROS[_k])


def drum_ratios(top: float) -> list[tuple[tuple[int, int], float]]:
    """The modes (m, n) of a circular membrane with f_mn/f_01 = j_mn/j_01 up to `top`, in order."""
    out = [(k, z / ZEROS[(0, 1)]) for k, z in ZEROS.items() if z / ZEROS[(0, 1)] <= top + 1e-9]
    return sorted(out, key=lambda t: t[1])


# ------------------------------------------------------------------------------------------- shading from above
def strips(c, f, x0, x1, y0, y1, rows: int = 90, pos="accent", neg="muted", kpos=0.72, kneg=0.8, inside=None):
    """Shade where f(x, y) > 0 with a light tint of `pos` and where f < 0 with a tint of `neg`, in horizontal strips.
    Each strip ends where f changes sign along the row (linear interpolation), so the edges are sharp across x;
    `inside(x, y)` limits the shading to a region (a disc)."""
    xs = np.linspace(x0, x1, 401)
    h = (y1 - y0) / rows
    for i in range(rows):
        y = y0 + (i + 0.5) * h
        v = np.array([f(x, y) for x in xs])
        ok = np.ones_like(v, bool) if inside is None else np.array([inside(x, y) for x in xs])
        s = np.where(ok, np.sign(v), 0)
        start = 0
        for j in range(1, len(xs) + 1):
            if j == len(xs) or s[j] != s[start]:
                if s[start] != 0:
                    xa, xb = xs[start], xs[j - 1]
                    if start > 0 and s[start - 1] != 0 and v[start - 1] != v[start]:
                        xa = xs[start - 1] + (xs[start] - xs[start - 1]) * v[start - 1] / (v[start - 1] - v[start])
                    if j < len(xs) and s[j] != 0 and v[j - 1] != v[j]:
                        xb = xs[j - 1] + (xs[j] - xs[j - 1]) * v[j - 1] / (v[j - 1] - v[j])
                    col = tint(pos, kpos) if s[start] > 0 else tint(neg, kneg)
                    yb, yt = y - h / 2, min(y + h, y1)      # each strip covers the seam of the one above
                    c.path([(xa, yb), (xb, yb), (xb, yt), (xa, yt)],
                           color=None, closed=True, fill=col, layer=1)
                start = j


def rect_mode(m, n, lx, ly):
    return lambda x, y: math.sin(m * math.pi * x / lx) * math.sin(n * math.pi * y / ly)


def disc_sectors(c, m, n, R=1.0, phase=0.0, pos="accent", neg="muted", kpos=0.72, kneg=0.8):
    """The sign regions of the circle mode (m, n) seen from above, as exact annular sectors: the radii of the nodal
    circles are j_mk/j_mn R for k < n, and the nodal diameters are where cos(m (theta - phase)) = 0."""
    radii = [0.0] + [ZEROS[(m, k)] / ZEROS[(m, n)] * R for k in range(1, n)] + [R]
    if m == 0:
        cuts = [0.0, 360.0]
    else:
        w = 180.0 / m
        cuts = [math.degrees(phase) - w / 2 + k * w for k in range(2 * m + 1)]
    for i in range(len(radii) - 1):
        r0, r1 = radii[i], radii[i + 1]
        for k in range(len(cuts) - 1):
            a0, a1 = cuts[k], cuts[k + 1]
            amid = math.radians(0.5 * (a0 + a1))
            rm = 0.5 * (r0 + r1)
            val = float(bessel_j(m, ZEROS[(m, n)] * rm / R)) * math.cos(m * (amid - phase))
            ts = np.radians(np.linspace(a0, a1, 40))
            outer = [(r1 * math.cos(t), r1 * math.sin(t)) for t in ts]
            inner = [(r0 * math.cos(t), r0 * math.sin(t)) for t in ts[::-1]] if r0 > 0 else [(0.0, 0.0)]
            col = tint(pos, kpos) if val > 0 else tint(neg, kneg)
            c.path(outer + inner, color=None, closed=True, fill=col, layer=1)
    return radii[1:-1], cuts


def disc_mode_top(c, m, n, R=1.0, phase=0.0, color="accent", width=1.2, dash="dashed"):
    """A circle mode from above: the sign regions, the rim, the nodal diameters and the nodal circles."""
    radii, cuts = disc_sectors(c, m, n, R, phase)
    c.circle((0, 0), R, color="ink", width=0.8)
    for r in radii:
        c.circle((0, 0), r, color=color, width=width, dash=dash)
    for k in range(m):
        a = math.radians(cuts[k])
        c.path([(-R * math.cos(a), -R * math.sin(a)), (R * math.cos(a), R * math.sin(a))], color=color, width=width,
               dash=dash)


# ------------------------------------------------------------------------------------------- surfaces in space
def surface(c, cam, quads, zs, light=(-0.4, -0.6, 0.7), edge="white", ewidth=0.15, kmin=0.25, kmax=0.92):
    """Fill the quadrilaterals of a surface in space back to front (the painter's method). quads is a list of
    4 x 3 arrays and zs the height of the middle of each; z > 0 is tinted with the accent, z < 0 with grey, and the
    tint follows the light on the face."""
    L = np.asarray(light, float)
    L /= np.linalg.norm(L)
    order = np.argsort([cam.depth(q.mean(axis=0)) for q in quads])
    for i in order:
        q = quads[i]
        nrm = np.cross(q[1] - q[0], q[3] - q[0])
        nn = np.linalg.norm(nrm)
        nrm = nrm / nn if nn > 0 else np.array([0, 0, 1.0])
        if nrm[2] < 0:
            nrm = -nrm
        b = max(0.0, float(nrm @ L))
        k = kmax - (kmax - kmin) * b ** 1.5
        col = tint("accent" if zs[i] >= 0 else "muted", k)
        c.path(cam.project(q), color=edge, width=ewidth, closed=True, fill=col)


def rect_quads(f, lx, ly, nx=26, ny=20):
    quads, zs = [], []
    xs, ys = np.linspace(0, lx, nx + 1), np.linspace(0, ly, ny + 1)
    for i in range(nx):
        for j in range(ny):
            pts = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
            quads.append(np.array([(x, y, f(x, y)) for x, y in pts]))
            zs.append(f(0.5 * (xs[i] + xs[i + 1]), 0.5 * (ys[j] + ys[j + 1])))
    return quads, zs


def disc_quads(f, R=1.0, nr=14, nt=48):
    quads, zs = [], []
    rs, ts = np.linspace(0, R, nr + 1), np.linspace(0, 2 * math.pi, nt + 1)
    for i in range(nr):
        for j in range(nt):
            pts = [(rs[i], ts[j]), (rs[i + 1], ts[j]), (rs[i + 1], ts[j + 1]), (rs[i], ts[j + 1])]
            quads.append(np.array([(r * math.cos(t), r * math.sin(t), f(r, t)) for r, t in pts]))
            zs.append(f(0.5 * (rs[i] + rs[i + 1]), 0.5 * (ts[j] + ts[j + 1])))
    return quads, zs
