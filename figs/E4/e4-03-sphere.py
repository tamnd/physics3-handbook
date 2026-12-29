"""E4, Chapter 3, fig:fim-sphere. The lines of E and of D of a uniformly polarized sphere.

Units with the radius a = 1, P along +z, and eps0 = 1 for the drawing. Outside, E is the field of the dipole
p = (4/3) pi a^3 P at the centre (eq:fim-sphere-out); inside it is uniform, E = -P/3 (eq:fim-sphere-in). D = E + P is
the same as E outside and (2/3) P inside. Both fields have axial symmetry, and their lines are the level curves of the
Stokes flux function psi (the flux through the circle of radius rho = r sin(theta) about the axis, over 2 pi):
outside psi = (P/3) a^3 sin^2(theta)/r for both, the lines r = C sin^2(theta) with C = P a^3/(3 psi); inside
psi_D = (P/3) rho^2 and psi_E = -(P/6) rho^2, straight vertical lines. At r = a the outside psi equals psi_D inside, so
each line of D runs on across the surface (the normal part of D, (2/3) P cos(theta), is the same on both sides;
asserted) and closes on itself: the line of level psi meets the sphere at rho = a/sqrt(C) and goes straight up inside.
The lines are drawn at the levels psi = 0.15 k (P/3) for k = 0 to 6, the same flux between neighbours, so their
density shows the strength of the field. The lines of E inside, of the same flux step, are at rho = sqrt(2 * 0.15 k)
for k = 0 to 3: half as dense in flux as D inside, and they point down. They start and end on the bound charge
sigma_b = P cos(theta) of the surface (plus signs on the upper half, minus signs on the lower half), so they do not
join the lines outside. The window is |x|, |z| <= 2.4.
"""

import math

import numpy as np

from _e4_03a import minus, plus
from phb.figlib import FULL, figure, style, tint

DPSI = 0.15
KS = range(1, 7)
CS = [1 / (DPSI * k) for k in KS]
WIN = 2.4
P = 1.0


def e_out(x, z):
    """The dipole field of the sphere outside, with p = (4/3) pi P (a = 1, eps0 = 1)."""
    r = math.hypot(x, z)
    ct, st = z / r, x / r
    er, et = 2 * ct * P / 3 / r ** 3, st * P / 3 / r ** 3
    return er * st + et * ct, er * ct - et * st


def psi_out(r, t):
    return P / 3 * math.sin(t) ** 2 / r


# the field inside, D inside, and the matching at the surface
E_IN, D_IN = -P / 3, -P / 3 + P
assert abs(D_IN - 2 * P / 3) < 1e-12
for t in np.linspace(0.1, math.pi - 0.1, 9):
    ex, ez = e_out(math.sin(t), math.cos(t))
    dn_out = ex * math.sin(t) + ez * math.cos(t)
    assert abs(dn_out - D_IN * math.cos(t)) < 1e-12                       # normal D is continuous
    assert abs(psi_out(1.0, t) - P / 3 * math.sin(t) ** 2) < 1e-12           # psi_D inside at rho = sin(t)
    et_out = ex * math.cos(t) - ez * math.sin(t)
    assert abs(et_out - (-E_IN * math.sin(t))) < 1e-12                     # tangential E is continuous
# the line r = C sin^2 meets the sphere at rho = 1/sqrt(C), where the line of D inside is
for C in CS:
    t = math.asin(1 / math.sqrt(C))
    assert abs(math.sin(t) - math.sqrt(DPSI * round(1 / (C * DPSI)))) < 1e-12
RHO_D = [math.sqrt(DPSI * k) for k in KS]
RHO_E = [math.sqrt(2 * DPSI * k) for k in KS if 2 * DPSI * k < 1]
assert len(RHO_E) == 3


def line_out(C, side):
    t = np.linspace(math.asin(1 / math.sqrt(C)), math.pi - math.asin(1 / math.sqrt(C)), 300)
    r = C * np.sin(t) ** 2
    pts = np.stack([side * r * np.sin(t), r * np.cos(t)], axis=1)
    ok = (np.abs(pts[:, 0]) <= WIN) & (np.abs(pts[:, 1]) <= WIN)
    pieces, cur = [], []
    for p, k in zip(pts, ok):
        if k:
            cur.append(p)
        elif cur:
            pieces.append(np.array(cur))
            cur = []
    if cur:
        pieces.append(np.array(cur))
    return [q for q in pieces if len(q) > 1]


def head(c, p, d, size=0.04, color="ink"):
    d = np.asarray(d, float)
    d = d / np.hypot(*d) * size
    p = np.asarray(p, float)
    c.path([p - d, p + d], color=color, width=style.VECTOR, arrow="->")


def outside(c):
    for C in CS:
        for side in (1, -1):
            for piece in line_out(C, side):
                c.path(piece, color="ink", width=style.VECTOR)
            if C <= WIN - 0.1:
                head(c, (side * C, 0.0), e_out(side * C, 0.0))
            else:
                t = math.asin(math.sqrt(1.9 / C))
                q = (side * 1.9 * math.sin(t), 1.9 * math.cos(t))
                head(c, q, e_out(*q))
                head(c, (q[0], -q[1]), e_out(q[0], -q[1]))
    for s in (1, -1):
        c.segment((0, s * 1.0), (0, s * WIN), color="ink", width=style.VECTOR)
        head(c, (0, s * 1.9), (0, 1))


def charges(c):
    for deg in (0, 36, -36, 72, -72):
        t = math.radians(deg)
        plus(c, (math.sin(t), math.cos(t)), 0.075)
        minus(c, (math.sin(t), -math.cos(t)), 0.075)


def ball(c):
    c.circle((0, 0), 1.0, color=None, fill=tint("muted", 0.86), layer=0)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)


def p_key(c):
    c.arrow((-2.2, -2.25), (-2.2, -1.55), color="accent", width=style.CURVE)
    c.label((-2.2, -1.9), "\\mathbf{P}", pos="right", color="accent")


ALT = ("Two square drawings of a shaded circle, a sphere polarized upward, with plus signs round its upper half and "
       "minus signs round its lower half, and a short upward accent arrow P in a corner. (a) The lines of E: "
       "outside, loops leave the upper half, bulge out to the left and right, and return to the lower half, with "
       "arrows pointing down where they cross the horizontal through the centre, and a line up the axis above and "
       "below; inside, a few straight vertical lines, farther apart than the lines outside, run from the upper "
       "surface down to the lower surface, with arrows pointing down. (b) The lines of D: the same loops outside, "
       "but each one now goes on into the sphere and runs straight up through it, so that every line closes on "
       "itself; the vertical lines inside are twice as many as in (a) and point up.")


@figure("e4-03-sphere", size=(FULL, 2.8), panels=2, alt=ALT)
def sphere(a, b):
    for c in (a, b):
        c.view(-WIN, WIN, -WIN, WIN)
        ball(c)
        outside(c)
    # (a) E inside: down
    for rho in [0.0] + RHO_E:
        for s in ((1,) if rho == 0 else (1, -1)):
            h = math.sqrt(1 - rho * rho)
            a.segment((s * rho, h), (s * rho, -h), color="ink", width=style.VECTOR)
            head(a, (s * rho, 0.45 * h), (0, -1))
    a.label((0, -0.45), "-\\mathbf{P}/3\\varepsilon_0", pos="center", size="footnotesize", halo=True)
    a.label((1.45, 1.55), "\\mathbf{E}", pos="right")
    # (b) D inside: up
    # the lines of D crowd near the surface, so only every second one carries an arrow
    for k, rho in enumerate([0.0] + RHO_D):
        for s in ((1,) if rho == 0 else (1, -1)):
            h = math.sqrt(1 - rho * rho)
            b.segment((s * rho, -h), (s * rho, h), color="ink", width=style.VECTOR)
            if k % 2 == 0:
                head(b, (s * rho, 0.45 * h), (0, 1))
    b.label((0, -0.45), "\\tfrac23\\mathbf{P}", pos="center", size="footnotesize", halo=True)
    b.label((1.45, 1.55), "\\mathbf{D}", pos="right")
    for c in (a, b):
        charges(c)
        p_key(c)
    a.caption = "lines of $\\mathbf{E}$"
    b.caption = "lines of $\\mathbf{D}$"
