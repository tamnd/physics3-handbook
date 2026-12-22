"""F3, Chapter 8, fig:ith-magnet-lines. The field lines of a bar magnet close on themselves; a box about one pole.

The magnet is a uniformly magnetised cylinder of length 3 and radius 0.5 (drawing units) along x, with N at the right.
Its field B is that of the surface current around it, taken as 60 equal circular loops spread evenly along its
length. In a plane through the axis the field lines are the curves psi = constant, where psi = rho A_phi is the sum of
the loop values (mu0 I/(pi k)) sqrt(a rho) [(1 - k^2/2) K(k) - E(k)] up to a constant factor, k^2 = 4 a rho/((a +
rho)^2 + (x - x_l)^2), with K and E by the arithmetic-geometric mean (numpy only). Each of the six lines above the axis
(and their mirror images below) has a level that is a fixed share of the largest value of psi: 0.08, 0.2, 0.35, 0.5,
0.65 and 0.8. The flux inside the radius rho is 2 pi psi, so the lines split the flux into equal-ish tubes; the outer
loops of the first lines run beyond the window; tiny closed curves (ripples next to the separate loops of current) are
left out. Arrowheads follow B = (1/rho) (d psi/d rho, -d psi/dx).
Panel (a): the magnet (grey) and its lines, outside and inside; inside, the lines run from S to N. Panel (b): the same
lines near the N end, and a box from x = 0.9 to 2.3 and from -0.7 to 0.7 across, drawn in an oblique view, about the
N end only; the magnet crosses its left face, and the part of that face inside the magnet is in the accent: there the
lines enter; elsewhere they leave. Asserted: B_x > 0 inside the middle of the magnet and < 0 just outside it; the
lines of the levels 0.65 and 0.8 are closed curves inside the window of (a); by the midpoint rule on the six faces,
the flux into the box equals the flux out of it to 1%, and the flux in equals 2 pi psi at the edge of the cut to 2%.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LM, AM, NL = 3.0, 0.5, 60
XL = -LM / 2 + (np.arange(NL) + 0.5) * LM / NL
LEVELS = (0.08, 0.2, 0.35, 0.5, 0.65, 0.8)
BOX = (0.9, 2.3, 0.7)                       # x from, x to, half the side
WA, NA = (-3.0, 3.0, -3.0, 3.0), 200        # window of (a) and its grid
WB, NB = (0.2, 3.0, -1.6, 1.6), 160         # window of (b)
SLANT = np.array([0.4, 0.3])                # where a unit of depth (z, away from the viewer) goes on the page


def ellipke(m):
    """The complete elliptic integrals K and E of the parameter m = k^2, by the arithmetic-geometric mean."""
    a, b, c = np.ones_like(m), np.sqrt(1 - m), np.sqrt(m)
    s, p = 0.5 * m, 0.5
    for _ in range(14):
        a, b, c = (a + b) / 2, np.sqrt(a * b), (a - b) / 2
        p *= 2
        s = s + 0.5 * p * c * c
    k = math.pi / (2 * a)
    return k, k * (1 - s)


def psi(x, r):
    """The flux function rho A_phi at (x, rho), up to a constant factor."""
    x, r = np.broadcast_arrays(np.asarray(x, float), np.maximum(np.asarray(r, float), 1e-9))
    out = np.zeros(x.shape)
    for x0 in XL:
        m = 4 * AM * r / ((AM + r) ** 2 + (x - x0) ** 2)
        k, e = ellipke(m)
        out += np.sqrt(AM * r / m) * ((1 - m / 2) * k - e)
    return out / NL


def bfield(x, r, h=1e-5):
    """B_x and B_rho at (x, rho), from psi by central differences."""
    bx = (psi(x, r + h) - psi(x, r - h)) / (2 * h * r)
    br = -(psi(x + h, r) - psi(x - h, r)) / (2 * h * r)
    return bx, br


def grid(win, n):
    """psi on the grid of ph.contour for the window win, from the upper half by symmetry."""
    xs, ys = np.linspace(win[0], win[1], n + 1), np.linspace(win[2], win[3], n + 1)
    xx, yy = np.meshgrid(xs, ys)
    g = np.zeros(xx.shape)
    up = yy >= 0
    g[up] = psi(xx[up], yy[up])
    g[~up] = psi(xx[~up], -yy[~up])
    return g


def lines(win, n, g, levels):
    """The field lines of the given levels (shares of PSIMAX) in the window, as polylines."""
    dx, dy = (win[1] - win[0]) / n, (win[3] - win[2]) / n

    def f(x, y):
        return g[int(round((y - win[2]) / dy)), int(round((x - win[0]) / dx))]
    return [(lv, p) for lv in levels for p in ph.contour(f, win, lv * PSIMAX, n) if len(p) >= 12]


PSIMAX = float(psi(0.0, np.linspace(0.45, 0.55, 101)).max())
GA, GB = grid(WA, NA), grid(WB, NB)
LA, LB = lines(WA, NA, GA, LEVELS), lines(WB, NB, GB, LEVELS)

assert bfield(0.0, 0.25)[0] > 0 and bfield(0.0, 0.75)[0] < 0
for _lv, _p in LA:
    if _lv >= 0.65:
        assert np.allclose(_p[0], _p[-1], atol=1e-9) and np.abs(_p).max() < 2.9


def box_flux(n=100):
    """The flux out of the box through its six faces, by the midpoint rule, as (out, in)."""
    x0, x1, h = BOX
    u = (np.arange(n) + 0.5) / n
    yy, zz = np.meshgrid(-h + 2 * h * u, -h + 2 * h * u)
    da = (2 * h / n) ** 2
    rr = np.hypot(yy, zz)
    parts = [bfield(x1, rr)[0] * da, -bfield(x0, rr)[0] * da]
    xx, zz2 = np.meshgrid(x0 + (x1 - x0) * u, -h + 2 * h * u)
    rr2 = np.hypot(h, zz2)
    top = bfield(xx, rr2)[1] * (h / rr2) * ((x1 - x0) / n) * (2 * h / n)
    parts += [top] * 4                       # the top, bottom, front and back faces alike
    flux = np.concatenate([p.ravel() for p in parts])
    return float(flux[flux > 0].sum()), float(-flux[flux < 0].sum())


_out, _in = box_flux()
assert abs(_out - _in) < 0.01 * _in
assert abs(_in - 2 * math.pi * float(psi(BOX[0], AM))) < 0.02 * _in

ALT = ("Two panels. (a) A bar magnet drawn as a grey rectangle, S at the left and N at the right, with its magnetic "
       "field lines: outside they leave the N end, curve round and come back into the S end; inside the magnet they "
       "run from S to N, so that each line is a closed loop. The outer lines run beyond the edge of the picture. (b) "
       "The same lines near the N end, with a box drawn about the N end only. The magnet crosses the left face of the "
       "box; the part of that face inside the magnet is in the accent colour, and there the lines go in. Everywhere "
       "else they come out, through the other five faces and the rest of the left face. The flux in equals the flux "
       "out.")


def tip(c, p, k, sign, back=4):
    """An arrowhead on the polyline p at the point k, pointing the way of B."""
    x, y = p[k]
    bx, br = bfield(x, abs(y))
    v = np.array([bx, br * np.sign(y)])
    d = p[min(k + 1, len(p) - 1)] - p[max(k - 1, 0)]
    q = p[max(k - back, 0):k + 2] if v @ d > 0 else p[k + back:max(k - 2, 0):-1]
    if len(q) >= 2:
        c.path(q, color="ink", width=style.VECTOR + 0.2, arrow="->")


def magnet_a(c):
    c.region([(-1.5, -0.5), (1.5, -0.5), (1.5, 0.5), (-1.5, 0.5)], color="ink", k=0.82, edge="ink")
    c.label((-1.1, 0), "\\mathrm{S}", pos="center")
    c.label((1.1, 0), "\\mathrm{N}", pos="center")


def page(x, y, z):
    return np.array([x, y]) + z * SLANT


def disc(x, r=AM, n=72):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.array([page(x, r * math.cos(s), r * math.sin(s)) for s in t])


@figure("f3-08-magnet-lines", size=(FULL, 3.0), panels=2, ratios=(1.12, 1.0), share=False, alt=ALT)
def magnet_lines(a, b):
    a.view(*WA)
    magnet_a(a)
    for lv, p in LA:
        a.path(p, color="ink", width=style.VECTOR)
        inner = np.where(np.abs(p[:, 1]) < AM)[0]
        if len(inner):
            tip(a, p, inner[np.argmin(np.abs(p[inner, 0] + 0.75 - 0.3 * LEVELS.index(lv)))], 1)
        if lv >= 0.5:
            tip(a, p, int(np.argmax(np.abs(p[:, 1]))), 1)
        else:
            for k in np.where(np.abs(np.abs(p[:-1, 1]) - 2.2) < 0.03)[0][:4]:
                tip(a, p, int(k), 1)
    a.caption = "field lines of a bar magnet"

    b.view(*WB)
    x0, x1, h = BOX
    xe = LM / 2
    end = disc(xe)
    top = int(np.argmax(end[:, 1] - 0 * end[:, 0]))
    bot = int(np.argmin(end[:, 1]))
    side = [(WB[0], end[bot, 1]), tuple(end[bot]), tuple(end[top]), (WB[0], end[top, 1])]
    b.region(side, color="ink", k=0.82)
    b.region(end, color="ink", k=0.82, edge="ink")
    b.segment((WB[0], end[top, 1]), end[top], color="ink")
    b.segment((WB[0], end[bot, 1]), end[bot], color="ink")
    cut = disc(x0)
    b.region(cut, color="accent", k=0.55, edge="accent", width=style.CURVE)
    b.label(page(xe, 0, 0), "\\mathrm{N}", pos="center", halo=True)
    for lv, p in LB:
        b.path(p, color="ink", width=style.VECTOR)
        inner = np.where((np.abs(p[:, 1]) < AM) & (p[:, 0] < x0))[0]
        if len(inner) and lv in (0.2, 0.65):
            tip(b, p, inner[np.argmin(np.abs(p[inner, 0] - 0.55))], 1)
        out = (p[:, 0] > x1) | (np.abs(p[:, 1]) > h) | (p[:, 0] < x0)
        s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
        for j in np.where(out[1:] != out[:-1])[0]:
            if abs(p[j, 1]) < AM and p[j, 0] < x0 + 0.1:
                continue                     # the line goes in through the cut
            far = s[j] + 0.3 if out[j + 1] else s[j] - 0.3
            tip(b, p, int(np.argmin(np.abs(s - far))), 1)
    corners = {(sx, sy, sz): page(x0 if sx < 0 else x1, sy * h, sz * h) for sx in (-1, 1) for sy in (-1, 1)
               for sz in (-1, 1)}
    hidden = (-1, -1, 1)
    for k, p in corners.items():
        for i in range(3):
            q = list(k)
            q[i] = -q[i]
            q = tuple(q)
            if k < q:
                dash = "dashed" if hidden in (k, q) else "solid"
                b.segment(p, corners[q], color="muted", width=style.CONSTR, dash=dash)
    b.text((1.6, -1.45), "flux in $=$ flux out", pos="center", halo=True)
    b.caption = "a box about the N end"
