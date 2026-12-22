"""F3, Chapter 8, fig:ith-wire-hole. A loop round a wire, and a loop beside it.

Both panels are the end view of a long straight wire (the dot) with the current out of the page, and the circles of
its field B = (mu0 I/(2 pi)) (-y, x)/s^2 about it at the distances 1.2, 1.74, 2.52 and 3.66 (each 1.45 times the one
before, so that they crowd where the field is strong), running counterclockwise. Panel (a): a loop that goes round the
wire, an ellipse with half-axes 2.9 and 2.0 turned by 25 degrees about (0.3, 0.25), in the accent, counterclockwise,
with the flat surface on it hatched; the wire crosses that surface, and so does every surface with that edge. The
circulation is mu0 I. Panel (b): a loop beside the wire, made of two arcs about the wire, at the distances 2 and 3 from
0 to 40 degrees, joined by two radial pieces, with the flat surface on it hatched; the wire does not cross it. The
field vectors (ink) at the distances of the two arcs, just below the loop, have lengths in the ratio 3 : 2. The
circulation is zero. Asserted, in units of mu0 I/(2 pi): the circulation around the ellipse by the trapezoid rule is
2 pi to 1e-9 and the wire is inside it; on the loop of (b), B times the arc length is the same on both arcs (pi times
40/180), the radial pieces give zero (B is at a right angle to them) and the sum by the trapezoid rule along the four
pieces is 0 to 1e-12.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

CIRCLES = [1.2 * 1.45 ** k for k in range(4)]
EC, EA, EB, ET = np.array([0.3, 0.25]), 2.9, 2.0, math.radians(25)
R1, R2, PHI = 2.0, 3.0, math.radians(40)
BPHI = math.radians(-35)        # where the field vectors at the distances of the two arcs start


def bfield(p):
    """B in units of mu0 I/(2 pi) at the points p (n x 2)."""
    p = np.atleast_2d(p)
    s2 = np.sum(p ** 2, axis=1)
    return np.stack([-p[:, 1] / s2, p[:, 0] / s2], axis=1)


def ellipse(t):
    u = np.stack([EA * np.cos(t), EB * np.sin(t)], axis=1)
    rot = np.array([[math.cos(ET), -math.sin(ET)], [math.sin(ET), math.cos(ET)]])
    return EC + u @ rot.T


def side_loop(n=200):
    """The loop of (b), counterclockwise, as four pieces of points."""
    a = np.linspace(0, PHI, n)
    out = np.stack([R2 * np.cos(a), R2 * np.sin(a)], axis=1)
    rin = np.linspace(R2, R1, n)
    down = np.stack([rin * math.cos(PHI), rin * math.sin(PHI)], axis=1)
    inn = out[::-1] * (R1 / R2)
    rout = np.linspace(R1, R2, n)
    up = np.stack([rout, 0 * rout], axis=1)
    return [out, down, inn, up]


def work(path, dpath, t0, t1, n=2001):
    """The integral of B . dr along the path r(t), t from t0 to t1, with the derivative dpath, by the trapezoid
    rule."""
    t = np.linspace(t0, t1, n)
    f = np.sum(bfield(path(t)) * dpath(t), axis=1)
    return float((t[1] - t[0]) * (np.sum(f) - (f[0] + f[-1]) / 2))


def polar(r, phi):
    return np.stack([r * np.cos(phi), r * np.sin(phi)], axis=1)


def arc(r):
    return (lambda t: polar(r + 0 * t, t)), (lambda t: polar(r + 0 * t, t + math.pi / 2))


def ray(phi):
    return (lambda t: polar(t, phi + 0 * t)), (lambda t: polar(1 + 0 * t, phi + 0 * t))


def dellipse(t):
    u = np.stack([-EA * np.sin(t), EB * np.cos(t)], axis=1)
    return u @ np.array([[math.cos(ET), -math.sin(ET)], [math.sin(ET), math.cos(ET)]]).T


_e = ellipse(np.linspace(0, 2 * math.pi, 301))
assert abs(work(ellipse, dellipse, 0, 2 * math.pi) - 2 * math.pi) < 1e-9
_inside = ((np.array([[math.cos(ET), math.sin(ET)], [-math.sin(ET), math.cos(ET)]]) @ (-EC)) / [EA, EB])
assert float(np.sum(_inside ** 2)) < 1
_w = [work(*arc(R2), 0, PHI), work(*ray(PHI), R2, R1), work(*arc(R1), PHI, 0), work(*ray(0.0), R1, R2)]
assert abs((1 / R2) * (R2 * PHI) - (1 / R1) * (R1 * PHI)) < 1e-15
assert abs(_w[0] - PHI) < 1e-12 and abs(_w[2] + PHI) < 1e-12
assert abs(_w[1]) < 1e-15 and abs(_w[3]) < 1e-15
assert abs(sum(_w)) < 1e-12

ALT = ("Two panels, each the end view of a long straight wire, a dot with the current out of the page, with circles "
       "of its magnetic field about it, closer together near the wire. (a) An ellipse in the accent colour goes round "
       "the wire; the flat surface on it is hatched, and the wire crosses it. The integral of B dot dr around it is "
       "mu0 I. (b) A loop beside the wire, made of two arcs about the wire and two radial pieces, hatched; the wire "
       "does not cross it. Just below it, the field arrow at the distance of the near arc is longer than the one at "
       "the far arc, but the near arc is shorter in the same ratio, so B times length is the same on both, and the "
       "integral around the loop is zero.")


def hatch(c, poly, step=0.32):
    """Thin lines at 45 degrees across the inside of the closed polygon poly."""
    poly = np.asarray(poly, float)
    u = poly[:, 0] - poly[:, 1]
    q = np.roll(poly, -1, axis=0)
    uq = q[:, 0] - q[:, 1]
    for k in np.arange(math.ceil(u.min() / step), math.floor(u.max() / step) + 1) * step:
        hit = (u - k) * (uq - k) < 0
        f = (k - u[hit]) / (uq[hit] - u[hit])
        xs = sorted(poly[hit, 0] + f * (q[hit, 0] - poly[hit, 0]))
        for x0, x1 in zip(xs[0::2], xs[1::2]):
            c.segment((x0, x0 - k), (x1, x1 - k), color="accent", width=style.CONSTR)


def field(c):
    for r, tip in zip(CIRCLES, (70, 150, 115, 200)):
        c.circle((0, 0), r, color="muted", width=style.CONSTR)
        t = np.radians(np.linspace(tip - 7 / r, tip + 4 / r, 6))
        c.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color="muted", width=style.VECTOR, arrow="->")
    c.circle((0, 0), 0.13, color="ink", width=style.CONSTR, fill="ink")
    c.view(-4.0, 4.0, -4.9, 3.9)


def tip(c, pts, at):
    k = int(at * (len(pts) - 1))
    c.path(pts[k - 3:k + 2], color="accent", width=style.CURVE + 0.3, arrow="->")


@figure("f3-08-wire-hole", size=(FULL, 2.85), panels=2, share=True, alt=ALT)
def wire_hole(a, b):
    field(a)
    hatch(a, _e[:-1])
    a.curve(_e)
    tip(a, _e, 0.12)
    tip(a, _e, 0.62)
    a.label((0, -4.25), "\\oint \\mathbf{B}\\cdot\\mathrm{d}\\mathbf{r} = \\mu_0 I", color="accent", pos="center")
    a.caption = "a loop round the wire"

    field(b)
    loop = np.concatenate(side_loop(60))
    hatch(b, loop)
    b.curve(loop, closed=True)
    out, down, inn, up = side_loop(60)
    tip(b, out, 0.6)
    tip(b, inn, 0.6)
    for r in (R1, R2):
        m = np.array([r * math.cos(BPHI), r * math.sin(BPHI)])
        b.vector(m, 2.0 * bfield(m)[0], color="ink", width=style.VECTOR)
    b.label((0, -4.25), "\\oint \\mathbf{B}\\cdot\\mathrm{d}\\mathbf{r} = 0", color="accent", pos="center")
    b.caption = "a loop beside the wire"
