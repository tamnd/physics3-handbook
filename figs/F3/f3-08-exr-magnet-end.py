"""F3, Chapter 8, fig:ith-exr-magnet-end. A sphere round the north end of a magnet (exr:ith-magnet-end).

A side view of a cylindrical magnet along x, of radius a (0.5 drawing units, standing for 5.0 mm) and length 8a, four
times its width; the left half is S (light grey) and the right half N (darker grey). Its field lines are those of a
uniformly magnetised cylinder, that is of the surface current round it, taken as 60 equal circular loops spread evenly
along its length (as in fig:ith-magnet-lines): in a plane through the axis the lines are the curves psi = constant,
psi = rho A_phi = sum of sqrt(a rho/k^2) [(1 - k^2/2) K(k) - E(k)], k^2 = 4 a rho/((a + rho)^2 + (x - x_l)^2), with K
and E by the arithmetic-geometric mean (numpy only), up to a constant factor. The lines drawn have the levels 0.3 and
0.75 of the largest value of psi, above and below the axis: inside the magnet they run from S to N (arrows to the
right), outside they leave the N end, loop round and enter the S end; each is closed, and the outer pair runs beyond
the edge of the picture. The dashed circle is the cut of a sphere about (2.8a, 0) through the edges of the middle
cross-section, (0, +-a); it holds the whole N half (asserted). The part of the sphere inside the magnet (the cut,
nearly a flat disc of area pi a^2) is in the accent: there the flux B pi a^2 = 0.40 T x pi (5.0 mm)^2 = 3.14e-5 Wb
enters the sphere (asserted), and its label sits under the lines. Asserted in the model: B_x > 0 in the
middle of the magnet and < 0 just outside it; by the midpoint rule along the circle, the flux in through the cut and the
flux out through the rest of the sphere agree to 2 %, and the flux in equals 2 pi psi(0, a) to 2 %.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

A_MM, B_IN = 5.0, 0.40
FLUX = B_IN * math.pi * (A_MM * 1e-3) ** 2
assert round(FLUX, 7) == 3.14e-5

AM, LM, NL = 0.5, 4.0, 60                    # radius and length of the magnet in the drawing, number of loops
XL = -LM / 2 + (np.arange(NL) + 0.5) * LM / NL
LEVELS = (0.3, 0.75)
XC = 1.4                                     # the centre of the sphere
RS = math.hypot(XC, AM)                      # its radius: through (0, +-a)
WIN, NG = (-3.4, 3.4, -2.35, 2.0), 220      # room under the lines for the label of the flux
assert math.hypot(LM / 2 - XC, AM) < RS and XC - RS > -0.1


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
    x, r = np.broadcast_arrays(np.asarray(x, float), np.maximum(np.abs(np.asarray(r, float)), 1e-9))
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


PSIMAX = float(psi(0.0, np.linspace(0.45, 0.55, 101)).max())
_xs, _ys = np.linspace(WIN[0], WIN[1], NG + 1), np.linspace(WIN[2], WIN[3], NG + 1)
_xx, _yy = np.meshgrid(_xs, _ys)
GRID = psi(_xx, _yy)


def _f(x, y):
    dx, dy = (WIN[1] - WIN[0]) / NG, (WIN[3] - WIN[2]) / NG
    return GRID[int(round((y - WIN[2]) / dy)), int(round((x - WIN[0]) / dx))]


LINES = [(lv, p) for lv in LEVELS for p in ph.contour(_f, WIN, lv * PSIMAX, NG) if len(p) >= 12]

assert bfield(0.0, 0.25)[0] > 0 and bfield(0.0, 0.75)[0] < 0


def sphere_flux(n=6000):
    """The flux in through the cut and out through the rest of the sphere, by the midpoint rule along the circle."""
    t = (np.arange(n) + 0.5) * math.pi / n
    x, r = XC + RS * np.cos(t), RS * np.sin(t)
    bx, br = bfield(x, r)
    dflux = (bx * np.cos(t) + br * np.sin(t)) * 2 * math.pi * r * RS * math.pi / n
    inside = (r < AM) & (np.abs(x) < LM / 2)
    return float(-dflux[inside].sum()), float(dflux[~inside].sum())


_in, _out = sphere_flux()
assert _in > 0 and abs(_in - _out) < 0.02 * _in
assert abs(_in - 2 * math.pi * float(psi(0.0, AM))) < 0.02 * _in

ALT = ("A side view of a cylindrical magnet, four times as long as it is wide, with S on the left half and N on the "
       "right half in two shades of grey. Field lines run inside it from S to N, leave the N end, loop round above "
       "and below, and enter the S end; the outer ones run beyond the edge of the picture. A dashed circle, the cut "
       "of a sphere, surrounds the whole N half and crosses the magnet at its middle. The short piece of the sphere "
       "inside the magnet is in the accent colour, labelled "
       "3.14 times 10 to the minus 5 webers in.")


def tip(c, p, k, back=4):
    """An arrowhead on the polyline p at the point k, pointing the way of B."""
    x, y = p[k]
    bx, br = bfield(x, abs(y))
    v = np.array([bx, br * np.sign(y)])
    d = p[min(k + 1, len(p) - 1)] - p[max(k - 1, 0)]
    q = p[max(k - back, 0):k + 2] if v @ d > 0 else p[k + back:max(k - 2, 0):-1]
    if len(q) >= 2:
        c.path(q, color="ink", width=style.VECTOR + 0.2, arrow="->")


@figure("f3-08-exr-magnet-end", size=(3.7, 2.45), alt=ALT)
def exr_magnet_end(c):
    c.view(*WIN)
    h = LM / 2
    c.region([(-h, -AM), (0, -AM), (0, AM), (-h, AM)], color="ink", k=0.88)
    c.region([(0, -AM), (h, -AM), (h, AM), (0, AM)], color="ink", k=0.74)
    c.polygon([(-h, -AM), (h, -AM), (h, AM), (-h, AM)], color="ink", width=style.VECTOR)
    for lv, p in LINES:
        c.path(p, color="ink", width=style.CONSTR)
        inner = np.where(np.abs(p[:, 1]) < AM)[0]
        if len(inner):
            tip(c, p, int(inner[np.argmin(np.abs(p[inner, 0] + 1.0))]))
        outer = np.where(np.abs(p[:, 1]) > AM + 0.05)[0]
        if len(outer):
            tip(c, p, int(outer[np.argmin(np.abs(p[outer, 0] - 0.5))]))
    c.label((-1.0, 0), "\\mathrm{S}", pos="center")
    c.label((1.0, 0), "\\mathrm{N}", pos="center")
    c.circle((XC, 0), RS, color="ink", width=style.VECTOR, dash="dashed")
    d = math.degrees(math.asin(AM / RS))
    c.arc((XC, 0), RS, 180 - d, 180 + d, color="accent", width=style.CURVE + 0.6)
    c.segment((-0.07, -0.3), (-0.45, -2.02), color="muted", width=style.CONSTR)
    c.text((-0.45, -2.02), f"${FLUX * 1e5:.2f}\\times 10^{{-5}}$ Wb in", pos="below", color="accent", gap=1)
