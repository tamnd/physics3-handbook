"""F3, Chapter 8, fig:ith-misc-hole. A potential round a wire, and one beside it.

Both panels are the end view of a long straight wire (a small circle with a dot, the current I out of the page) with
the circles of its field B = mu0 I phi-hat/(2 pi s) about it at the distances 1.2, 1.74, 2.52 and 3.66 (thin grey,
each 1.45 times the one before, as in fig:ith-wire-hole), with arrows counterclockwise. The eight rays from the wire
every 45 degrees (thin ink) are the contour lines of U = -mu0 I phi/(2 pi), so that U falls by mu0 I/8 from one ray
to the next, counterclockwise. Panel (a): the rays are labelled with U, from U = 0 at phi = 0 to -7 mu0 I/8 at phi =
315 degrees; a loop round the wire, the ellipse of fig:ith-wire-hole (half-axes 2.9 and 2.0, turned by 25 degrees,
about (0.3, 0.25)), in the accent, counterclockwise, with a dot where it crosses phi = 0 (its start, where U jumps),
and the note that back at the start U has fallen by mu0 I. Panel (b): a loop beside the wire, a circle of radius 1.3
about the point at the distance 2.6 from the wire at 22.5 degrees, in the accent, counterclockwise; it crosses the
rays at 0 and 45 degrees (labelled U = 0 and -mu0 I/8) twice each, at the dots, and no other ray, and U comes back to
its value. Asserted: the step between rays is mu0 I/8 (2 pi/8 in units of mu0 I/(2 pi)); for I = 10 A, mu0 I =
1.2566e-5 T m (the text prints 1.26e-5) and the step 1.571e-6 T m; the sum of the changes of U along a polygon of 400
points on each loop, from the changes of phi brought into (-pi, pi], is -mu0 I for (a) and 0 for (b), to 1e-12 (in
units of mu0 I); the wire is inside the loop of (a) and outside that of (b); the loop of (a) crosses each ray once,
counterclockwise, and that of (b) crosses the rays at 0 and 45 degrees twice each, once each way, and no other ray.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

MU0 = 1.25663706212e-6
I_TEXT = 10.0
CIRCLES = [1.2 * 1.45 ** k for k in range(4)]
RAYS = [45 * k for k in range(8)]
R_RAY = 4.0
EC, EA, EB, ET = np.array([0.3, 0.25]), 2.9, 2.0, math.radians(25)
SC, SR = 2.6 * np.array([math.cos(math.radians(22.5)), math.sin(math.radians(22.5))]), 1.3


def ellipse(t):
    u = np.stack([EA * np.cos(t), EB * np.sin(t)], axis=1)
    rot = np.array([[math.cos(ET), -math.sin(ET)], [math.sin(ET), math.cos(ET)]])
    return EC + u @ rot.T


def side(t):
    return SC + SR * np.stack([np.cos(t), np.sin(t)], axis=1)


def wrapped(d):
    """Changes of an angle brought into (-pi, pi]."""
    return d - 2 * math.pi * np.ceil((d - math.pi) / (2 * math.pi))


def drop(loop, n=400):
    """The change of U around the closed loop, in units of mu0 I, from a polygon of n points."""
    p = loop(np.linspace(0, 2 * math.pi, n, endpoint=False))
    phi = np.arctan2(p[:, 1], p[:, 0])
    return float(-np.sum(wrapped(np.diff(np.append(phi, phi[0])))) / (2 * math.pi))


def crossings(loop, alpha, n=400):
    """The crossings of the ray at alpha (degrees) by the closed loop: +1 counterclockwise, -1 clockwise."""
    p = loop(np.linspace(0, 2 * math.pi, n, endpoint=False))
    q = np.roll(p, -1, axis=0)
    a = math.radians(alpha)
    rot = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    u, v = p @ rot.T, q @ rot.T
    hit = (u[:, 1] <= 0) & (v[:, 1] > 0) | (u[:, 1] > 0) & (v[:, 1] <= 0)
    x = u[:, 0] + (v[:, 0] - u[:, 0]) * (0 - u[:, 1]) / np.where(hit, v[:, 1] - u[:, 1], 1)
    return [int(np.sign(v[k, 1] - u[k, 1])) for k in np.nonzero(hit & (x > 0))[0]]


def inside(loop, n=400):
    """Is the wire (the origin) inside the closed loop? By the number of turns of the loop about it."""
    return abs(round(drop(loop, n))) == 1


STEP = 2 * math.pi / 8
assert abs(STEP / (2 * math.pi) - 1 / 8) < 1e-15
MU0I = MU0 * I_TEXT
assert f"{MU0I:.4e}" == "1.2566e-05" and f"{MU0I:.2e}" == "1.26e-05" and f"{MU0I / 8:.3e}" == "1.571e-06"
assert abs(drop(ellipse) + 1) < 1e-12 and abs(drop(side)) < 1e-12
assert inside(ellipse) and not inside(side)
assert np.hypot(*SC) > SR and 2.6 * math.sin(math.radians(22.5)) < SR < 2.6 * math.sin(math.radians(67.5))
assert all(crossings(ellipse, al) == [1] for al in RAYS)
assert sorted(crossings(side, 0)) == [-1, 1] and sorted(crossings(side, 45)) == [-1, 1]
assert all(crossings(side, al) == [] for al in RAYS[2:])
assert np.hypot(*SC) + SR < R_RAY

ALT = ("Two panels, each the end view of a long straight wire, a small circle with a dot for the current I out of the "
       "page, with grey circles of its magnetic field about it, running counterclockwise. Eight rays leave the wire "
       "every 45 degrees: they are the contour lines of U, equal to minus mu0 I phi over 2 pi. (a) The rays are "
       "labelled with U: 0 on the ray to the right, then minus one eighth of mu0 I, minus a quarter, and so on, "
       "counterclockwise, down to minus seven eighths of mu0 I on the ray below and to the right. An ellipse in the "
       "accent colour goes counterclockwise round the wire and crosses all eight rays; a dot marks its start on the "
       "ray U = 0, and a note says that back at the start U has fallen by mu0 I. (b) A small circle in the accent "
       "colour beside the wire, not round it, crosses the ray U = 0 and the ray minus one eighth of mu0 I twice each, "
       "at four dots, once each way, and a note says that U comes back to its value.")

ULAB = ["U = 0", "-\\mu_0 I/8", "-\\mu_0 I/4", "-3\\mu_0 I/8", "-\\mu_0 I/2", "-5\\mu_0 I/8", "-3\\mu_0 I/4",
        "-7\\mu_0 I/8"]


def field(c):
    for r, tip in zip(CIRCLES, (70, 160, 115, 200)):
        c.circle((0, 0), r, color="muted", width=style.CONSTR)
        t = np.radians(np.linspace(tip - 7 / r, tip + 4 / r, 6))
        c.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color="muted", width=style.VECTOR, arrow="->")
    for al in RAYS:
        u = np.array([math.cos(math.radians(al)), math.sin(math.radians(al))])
        c.path([0.32 * u, R_RAY * u], color="ink", width=style.CONSTR)
    c.circle((0, 0), 0.22, color="ink", width=style.CONSTR)
    c.circle((0, 0), 0.07, color="ink", width=style.CONSTR, fill="ink")
    c.label((0, 0), "I", pos=112.5, gap=4)


def tip(c, pts, at):
    k = int(at * (len(pts) - 1))
    c.path(pts[k - 3:k + 2], color="accent", width=style.CURVE + 0.3, arrow="->")


def ray_label(c, k):
    al = math.radians(RAYS[k])
    c.label((R_RAY * math.cos(al), R_RAY * math.sin(al)), ULAB[k], pos=RAYS[k], gap=2)


@figure("f3-08-misc-hole", size=(FULL, 2.9), panels=2, share=True, alt=ALT)
def misc_hole(a, b):
    field(a)
    for k in range(8):
        ray_label(a, k)
    pa = ellipse(np.linspace(0, 2 * math.pi, 301))
    a.curve(pa, color="accent", width=style.CURVE)
    tip(a, pa, 0.30)
    tip(a, pa, 0.80)
    t0 = min(np.linspace(-1, 1, 20001), key=lambda t: abs(ellipse(np.array([t]))[0, 1]))
    a.point(ellipse(np.array([t0]))[0], r=1.8, color="accent")
    a.text((0, -5.0), "back at the start, $U$ has fallen by $\\mu_0 I$", pos="below")
    a.view(-5.3, 5.3, -5.6, 4.6)
    a.caption = "a loop round the wire"

    field(b)
    for k in (0, 1):
        ray_label(b, k)
    pb = side(np.linspace(0, 2 * math.pi, 301))
    b.curve(pb, color="accent", width=style.CURVE)
    tip(b, pb, 0.06)
    tip(b, pb, 0.75)
    for al in (0, 45):
        u = np.array([math.cos(math.radians(al)), math.sin(math.radians(al))])
        d = float(SC @ u)
        h = math.sqrt(SR ** 2 - (float(SC @ SC) - d ** 2))
        for t in (d - h, d + h):
            b.point(t * u, r=1.8, color="accent")
    b.text((0, -5.0), "$U$ comes back to its value", pos="below")
    b.view(-5.3, 5.3, -5.6, 4.6)
    b.caption = "a loop beside the wire"
