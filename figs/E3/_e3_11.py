"""E3, Chapter 11: the shared models and numbers of the figures of Fourier optics (the writer's calc11.py, on numpy
arrays). No scipy. Lengths in mm and spatial frequencies in mm^-1 unless a name says otherwise.

The transform of a mask of transmission t(x', y') is, as in eq:fop-transform,
    T(f_x, f_y) = integral t(x', y') exp(i 2 pi (f_x x' + f_y y')) dx' dy',
and the far field, or the field in the focal plane of a lens, is proportional to T at f_x = X/(lambda f).

- LAM = 650e-9 m (from _e3_10) and LAM_MM = 650e-6 mm, the red laser of the chapter.
- sinc(b) = sin(b)/b and sinc2 (from _e3_10).
- slit_T(fx, a): a slit of width a, T = a sinc(pi a f_x); its zeros lie at f_x = m/a.
- circle_T(fr, D): a round hole of diameter D, T = (pi D^2/4) 2 J_1(u)/u with u = pi D f_r, by j1 of _e3_10;
  |T|^2 / T(0)^2 = airy(u). The first dark ring lies at f_r D = 3.8317/pi = 1.2197 (asserted). The series j1 is good
  to 1e-9 out to u = 18, the far corner of a pattern of e3-11-apertures (asserted against the integral form of J_1).
- polygon_T(fx, fy, verts): any polygon with its corners counter-clockwise, by the divergence theorem as a sum over
  its edges. With q = 2 pi (f_x, f_y), and for each edge from a to b, e = b - a and its middle m = (a + b)/2,
      T = sum over edges of (q_x e_y - q_y e_x) exp(i q.m) sinc(q.e/2) / (i |q|^2),
  and T(0, 0) is the area. Asserted: for a square it equals the product of two slits to 1e-12; for an equilateral
  triangle T(0, 0) is sqrt(3)/4 s^2; a real mask gives |T(-f)| = |T(f)| (the half-turn symmetry); and a direct sum
  over a fine grid of the triangle agrees.
- nslit(fx, N, d): the factor of N equal slits d apart, [sin(N pi d f_x)/(N sin(pi d f_x))]^2, 1 at the orders.
- gauss(x, w) = exp(-x^2/w^2) and gauss_T(fx, w) = sqrt(pi) w exp(-pi^2 w^2 f_x^2), its transform (asserted by a
  sum); |G|^2 falls to 1/e^2 at f_x = 1/(pi w).
- bars_I(m): the dots of a grating of bars, open and dark in equal widths, in units of the middle dot:
  sinc^2(pi m/2), so 1 at m = 0, (2/(m pi))^2 = 0.405, 0.045, 0.016 at m = 1, 3, 5, and 0 at the even orders
  (asserted). The cosine grating t = 1/2 + (1/2) cos(2 pi x'/d) gives 1/4 at m = 1 (COS_I1).
- logshade(v, lo): a grey for v on a logarithmic scale, black at lo = 1e-4 and below, white at 1, in 16 equal steps
  of log v (the steps of logshade in _e3_10b, so that the shaded patterns of chapters 10 and 11 look alike).
- shade_grid(f, xs, ys, vals, shade): cells centred on the samples xs, ys (even steps) in the frame f, each shaded
  by shade(value); cells of one row and one shade are joined, equal joined runs of neighbouring rows are joined
  too, and each block is drawn a little larger (an eighth of a cell on each side), lightest last, so that no seam
  of the black ground shows.
- soft_dot(f, x, y, peak, sigma, shade): a dot of the Gaussian profile peak exp(-r^2/(2 sigma^2)) on black, as
  discs at the radii where the profile crosses the steps of logshade.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_07 import hexcol
from _e3_10 import LAM, W, airy, j1, sinc, sinc2  # noqa: F401

LAM_MM = LAM * 1e3
LO = 1e-4
AIRY_ZERO = 3.8317 / math.pi
COS_I1 = 0.25


def slit_T(fx, a):
    return a * sinc(np.pi * a * np.asarray(fx, float))


def circle_T(fr, D):
    """The transform of a round hole of diameter D, at the radial frequency fr (a number or an array)."""
    u = np.pi * D * np.asarray(fr, float)
    out = np.ones_like(u)
    nz = np.abs(u) > 1e-12
    out[nz] = 2 * j1(u[nz]) / u[nz]
    out = np.pi * D * D / 4 * out
    return out if out.ndim else float(out)


def polygon_area(verts):
    v = np.asarray(verts, float)
    x, y = v[:, 0], v[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def polygon_T(fx, fy, verts):
    """The transform of a polygon (corners counter-clockwise) at (fx, fy), numbers or arrays of one shape."""
    fx, fy = np.broadcast_arrays(np.asarray(fx, float), np.asarray(fy, float))
    qx, qy = 2 * np.pi * fx, 2 * np.pi * fy
    q2 = qx * qx + qy * qy
    small = q2 < 1e-18
    q2s = np.where(small, 1.0, q2)
    v = np.asarray(verts, float)
    out = np.zeros(fx.shape, complex)
    for a, b in zip(v, np.roll(v, -1, axis=0)):
        e, m = b - a, (a + b) / 2
        out = out + (qx * e[1] - qy * e[0]) * np.exp(1j * (qx * m[0] + qy * m[1])) \
            * sinc((qx * e[0] + qy * e[1]) / 2) / (1j * q2s)
    out = np.where(small, polygon_area(v), out)
    return out if out.ndim else complex(out)


def nslit(fx, N, d):
    """[sin(N pi d fx)/(N sin(pi d fx))]^2, 1 at the orders d fx = integer."""
    s = np.pi * d * np.asarray(fx, float)
    den = N * np.sin(s)
    near = np.abs(den) < 1e-9
    out = np.ones_like(s)
    out[~near] = (np.sin(N * s[~near]) / den[~near]) ** 2
    return out if out.ndim else float(out)


def gauss(x, w):
    return np.exp(-(np.asarray(x, float) / w) ** 2)


def gauss_T(fx, w):
    return math.sqrt(math.pi) * w * np.exp(-(math.pi * w * np.asarray(fx, float)) ** 2)


def bars_I(m):
    """The dot of the order m of a grating of bars, open and dark in equal widths, in units of the middle dot."""
    return sinc2(np.pi * np.asarray(m, float) / 2)


def triangle(s):
    """The corners of an equilateral triangle of side s, counter-clockwise, its centre at the origin, a side at the
    bottom."""
    h = s * math.sqrt(3) / 2
    return [(-s / 2, -h / 3), (s / 2, -h / 3), (0.0, 2 * h / 3)]


def logshade(v, lo=LO):
    if v <= lo:
        return "#000000"
    s = min(15, int(16 * math.log10(v / lo) / -math.log10(lo)))
    g = s / 15
    return hexcol((g, g, g))


def _scale(f):
    p0, p1 = np.asarray(f(0.0, 0.0), float), np.asarray(f(1.0, 0.0), float)
    return float(p1[0] - p0[0])


def shade_grid(f, xs, ys, vals, shade=logshade):
    """Shade the cells of the samples vals[j, i] at (xs[i], ys[j]) in the frame f, on a black ground. Gives the
    number of blocks drawn."""
    c = f.c
    dx, dy = xs[1] - xs[0], ys[1] - ys[0]
    xa, xb, ya, yb = xs[0] - dx / 2, xs[-1] + dx / 2, ys[0] - dy / 2, ys[-1] + dy / 2
    c.polygon([f(xa, ya), f(xb, ya), f(xb, yb), f(xa, yb)], fill="#000000", color=None)
    blocks, open_ = [], {}
    for j in range(len(ys)):
        runs = []
        for i in range(len(xs)):
            col = shade(float(vals[j, i]))
            if runs and runs[-1][2] == col:
                runs[-1][1] = i
            else:
                runs.append([i, i, col])
        now = {(i0, i1, col) for i0, i1, col in runs if col != "#000000"}
        for key in [k for k in open_ if k not in now]:
            blocks.append((key, open_.pop(key), j - 1))
        for key in now:
            open_.setdefault(key, j)
    blocks += [(key, j0, len(ys) - 1) for key, j0 in open_.items()]
    blocks.sort(key=lambda b: b[0][2])
    for (i0, i1, col), j0, j1 in blocks:
        x0, x1 = max(xa, xs[i0] - 0.625 * dx), min(xb, xs[i1] + 0.625 * dx)
        y0, y1 = max(ya, ys[j0] - 0.625 * dy), min(yb, ys[j1] + 0.625 * dy)
        c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], fill=col, color=None)
    return len(blocks)


def soft_dot(f, x, y, peak, sigma, lo=LO):
    """A dot of the profile peak exp(-r^2/(2 sigma^2)) at (x, y) of the frame f, as discs of the steps of logshade.
    Gives the number of discs."""
    k = _scale(f)
    n = 0
    for s in range(1, 16):
        level = lo * 10 ** (s * -math.log10(lo) / 16)
        if peak <= level:
            break
        r = sigma * math.sqrt(2 * math.log(peak / level))
        g = s / 15
        f.c.circle(f(x, y), r * k, fill=hexcol((g, g, g)), color=None)
        n += 1
    return n


# the checks of the models
assert abs(AIRY_ZERO - 1.2197) < 1e-4
assert abs(circle_T(AIRY_ZERO / 0.10, 0.10)) < 1e-6
_tau = (np.arange(4000) + 0.5) * math.pi / 4000
for _x in (3.8317, 10.17, 17.8):
    assert abs(float(j1(_x)) - float(np.mean(np.cos(_tau - _x * np.sin(_tau))))) < 1e-9
_sq = [(-0.05, -0.05), (0.05, -0.05), (0.05, 0.05), (-0.05, 0.05)]
_fx, _fy = np.array([3.0, 7.5, -12.0, 0.0]), np.array([1.0, -4.0, 22.0, 9.0])
assert np.max(np.abs(polygon_T(_fx, _fy, _sq) - slit_T(_fx, 0.10) * slit_T(_fy, 0.10))) < 1e-12
_tri = triangle(0.10)
assert abs(polygon_T(0.0, 0.0, _tri) - math.sqrt(3) / 4 * 0.01) < 1e-15
assert abs(abs(polygon_T(7.0, 3.0, _tri)) - abs(polygon_T(-7.0, -3.0, _tri))) < 1e-15
assert abs(abs(polygon_T(7.0, 3.0, _tri)) - abs(polygon_T(3.0, 7.0, _tri))) > 1e-6
_g = (np.arange(1200) + 0.5) / 1200 * 0.12 - 0.06
_X, _Y = np.meshgrid(_g, _g)
_h = 0.10 * math.sqrt(3) / 2
_in = (_Y > -_h / 3) & (_Y < 2 * _h / 3 - math.sqrt(3) * np.abs(_X))
_num = np.sum(_in * np.exp(2j * np.pi * (7.0 * _X + 3.0 * _Y))) * (0.12 / 1200) ** 2
assert abs(_num - polygon_T(7.0, 3.0, _tri)) < 5e-3 * abs(_num)
assert abs(nslit(4.0, 5, 0.25) - 1) < 1e-12 and nslit(4.8, 5, 0.25) < 1e-20
_xg = np.linspace(-6.0, 6.0, 24001)
assert abs(np.sum(gauss(_xg, 0.5) * np.cos(2 * np.pi * 0.7 * _xg)) * 5e-4 - gauss_T(0.7, 0.5)) < 1e-9
assert [round(float(bars_I(m)), 3) for m in (1, 3, 5)] == [0.405, 0.045, 0.016]
assert all(abs(float(bars_I(m)) - (2 / (m * math.pi)) ** 2) < 1e-15 for m in (1, 3, 5))
assert all(float(bars_I(m)) < 1e-30 for m in (2, 4)) and bars_I(0.0) == 1.0


# Part 2 of the chapter (the 4f system and spatial filtering). Added after part 1; nothing above is changed.
#
# - MESH_D = 0.10 mm and MESH_A = 0.07 mm: the mesh of the opening, open squares 0.07 mm wide with the period 0.10 mm.
# - mesh_env(m): the irradiance of the dot of the order m along one axis, in units of the middle dot,
#   sinc^2(pi a m/d); the dot (m, n) has mesh_env(m) mesh_env(n).
# - mesh_dots(f, xm, spacing, sig, keep): the dots of the mesh in the focal plane, on black, in the window -xm..xm of
#   the frame f: soft_dot at (m, n) spacing with the peak mesh_env(m) mesh_env(n). keep(X, Y) can leave dots out.
# - mesh_t(n, per): the mesh sampled on n x n periods with per samples a period, at x = k/per in units of the
#   period, and its transmission 0 or 1 (open where the place in the period lies between 0.15 and 0.85, so that
#   0.70 of the samples of a period are open and t(-x) = t(x) on the samples).
# - filtered(t, step, keep): the field behind a 4f system with f_1 = f_2 (no turn-over of the axes drawn): the 2D FFT
#   of the samples t (step in mm), times keep(f_x, f_y) at the frequencies of the FFT in mm^-1, and the inverse FFT.
# - linshade(v): a grey for v from 0 (black) to 1 (white) on a linear scale, in 16 equal steps.
# - CARD and CARD_OPACITY: the fill of a card in a Fourier plane, drawn over the dots so that they show through dimly.

MESH_D, MESH_A = 0.10, 0.07
CARD, CARD_OPACITY = "muted", 0.8


def mesh_env(m):
    return sinc2(np.pi * MESH_A * np.asarray(m, float) / MESH_D)


def mesh_dots(f, xm, spacing, sig, keep=None):
    """Black ground over -xm..xm of the frame f, and the dots of the mesh that lie inside it. Gives the list of the
    orders (m, n) drawn."""
    f.c.polygon([f(-xm, -xm), f(xm, -xm), f(xm, xm), f(-xm, xm)], fill="#000000", color=None)
    top = int(xm / spacing)
    drawn = []
    for m in range(-top, top + 1):
        for n in range(-top, top + 1):
            x, y = m * spacing, n * spacing
            if max(abs(x), abs(y)) + 3 * sig > xm or (keep is not None and not keep(x, y)):
                continue
            soft_dot(f, x, y, float(mesh_env(m) * mesh_env(n)), sig)
            drawn.append((m, n))
    return drawn


def mesh_t(n, per):
    x = np.arange(n * per) / per
    fr = x - np.floor(x)
    t1 = (np.abs(fr - 0.5) < 0.35).astype(float)
    return x, np.outer(t1, t1)


def filtered(t, step, keep):
    fx = np.fft.fftfreq(t.shape[1], step)
    fy = np.fft.fftfreq(t.shape[0], step)
    FX, FY = np.meshgrid(fx, fy)
    return np.fft.ifft2(np.fft.fft2(t) * keep(FX, FY))


def linshade(v):
    g = min(15, max(0, int(round(15 * float(v))))) / 15
    return hexcol((g, g, g))


assert [round(float(mesh_env(m)), 4) for m in range(3)] == [1.0, 0.1353, 0.0468]
_x, _t = mesh_t(2, 50)
assert abs(_t.mean() - 0.49) < 1e-12 and _t.shape == (100, 100) and np.array_equal(_t, np.roll(_t[::-1], 1, 0))
assert np.max(np.abs(filtered(_t, 0.002, lambda fx, fy: np.ones_like(fx)) - _t)) < 1e-12
assert abs(np.max(np.abs(filtered(_t, 0.002, lambda fx, fy: (np.hypot(fx, fy) < 1.0).astype(float)))) - 0.49) < 1e-12
assert linshade(0.0) == "#000000" and linshade(1.0) == hexcol((1.0, 1.0, 1.0))
