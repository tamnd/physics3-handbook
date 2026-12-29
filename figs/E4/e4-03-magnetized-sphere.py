"""E4, Chapter 3, fig:fim-magnetized-sphere. The lines of B and of H of a uniformly magnetized sphere.

Units with the radius a = 1, M along +z, and mu0 = 1 for the drawing. Outside, B = H is the field of the dipole
m = (4/3) pi a^3 M at the centre; inside, H = -M/3 and B = H + M = (2/3) M (eq:fim-magnetized-sphere). Both fields
have axial symmetry, and their lines are the level curves of the Stokes flux function psi (the flux through the
circle of radius rho = r sin(theta) about the axis, over 2 pi): outside psi = (M/3) a^3 sin^2(theta)/r for both, the
lines r = C sin^2(theta) with C = M a^3/(3 psi); inside psi_B = (M/3) rho^2 and psi_H = -(M/6) rho^2, straight
vertical lines. At r = a the outside psi equals psi_B inside, so each line of B runs on across the surface (the normal
part of B, (2/3) M cos(theta), is the same on both sides; asserted) and closes on itself. The part of H along the
surface is (M/3) sin(theta) on both sides (asserted). Just outside the north pole B = (2/3) M, the field inside, and
just outside the equator B = -(1/3) M, half as large and pointing down (asserted). The lines are drawn at the levels
psi = 0.15 k (M/3) for k = 0 to 6, the same flux between neighbours, so their density shows the strength of the field;
the lines of H inside, of the same flux step, are at rho = sqrt(2 * 0.15 k) for k = 0 to 3, half as dense, and point
down. (a) The bound current K_b = M x n = M sin(theta) phi on the surface: marks out of the page on the left of the
rim and into the page on the right (phi is +y, into the page, at +x, with x to the right and z up), between the
places where the lines cross the surface, each of a size that grows with sin(theta). (b) The magnetic charge
sigma_m = M . n = M cos(theta): plus signs on the upper half, minus signs on the lower half, where the lines of H
inside start and end. The window is |x|, |z| <= 2.4.
"""

import math

import numpy as np

from _e4_03a import minus, plus
from _e4_03c import head
from phb.figlib import FULL, figure, style, tint

DPSI = 0.15
KS = range(1, 7)
CS = [1 / (DPSI * k) for k in KS]
WIN = 2.4
M = 1.0


def b_out(x, z):
    """The dipole field of the sphere outside, with m = (4/3) pi M (a = 1, mu0 = 1)."""
    r = math.hypot(x, z)
    ct, st = z / r, x / r
    br, bt = 2 * ct * M / 3 / r ** 3, st * M / 3 / r ** 3
    return br * st + bt * ct, br * ct - bt * st


def psi_out(r, t):
    return M / 3 * math.sin(t) ** 2 / r


# the fields inside and the matching at the surface
H_IN, B_IN = -M / 3, -M / 3 + M
assert abs(B_IN - 2 * M / 3) < 1e-12
for t in np.linspace(0.1, math.pi - 0.1, 9):
    bx, bz = b_out(math.sin(t), math.cos(t))
    assert abs(bx * math.sin(t) + bz * math.cos(t) - B_IN * math.cos(t)) < 1e-12      # normal B is continuous
    assert abs(psi_out(1.0, t) - M / 3 * math.sin(t) ** 2) < 1e-12                    # psi_B inside at rho = sin t
    assert abs(bx * math.cos(t) - bz * math.sin(t) - (-H_IN * math.sin(t))) < 1e-12   # tangential H is continuous
assert abs(b_out(0, 1)[1] - B_IN) < 1e-12 and abs(b_out(1, 0)[1] + M / 3) < 1e-12 and b_out(1, 0)[0] == 0
for C in CS:
    t = math.asin(1 / math.sqrt(C))
    assert abs(math.sin(t) - math.sqrt(DPSI * round(1 / (C * DPSI)))) < 1e-12
RHO_B = [math.sqrt(DPSI * k) for k in KS]
RHO_H = [math.sqrt(2 * DPSI * k) for k in KS if 2 * DPSI * k < 1]
assert len(RHO_H) == 3
# the marks of the bound current: between the polar angles where the lines cross the surface, and at the equator
CROSS = [math.degrees(math.asin(r)) for r in RHO_B]
MARKS = [(a + b) / 2 for a, b in zip(CROSS[::2], CROSS[1::2])] + [90.0]
assert all(min(abs(m - c) for c in CROSS) > 3.5 for m in MARKS)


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


def outside(c):
    for C in CS:
        for side in (1, -1):
            for piece in line_out(C, side):
                c.path(piece, color="ink", width=style.VECTOR)
            if C <= WIN - 0.1:
                head(c, (side * C, 0.0), b_out(side * C, 0.0))
            else:
                t = math.asin(math.sqrt(1.9 / C))
                q = (side * 1.9 * math.sin(t), 1.9 * math.cos(t))
                head(c, q, b_out(*q))
                head(c, (q[0], -q[1]), b_out(q[0], -q[1]))
    for s in (1, -1):
        c.segment((0, s * 1.0), (0, s * WIN), color="ink", width=style.VECTOR)
        head(c, (0, s * 1.9), (0, 1))


def ball(c):
    c.circle((0, 0), 1.0, color=None, fill=tint("muted", 0.86), layer=0)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)


def m_key(c):
    c.arrow((-2.2, -2.25), (-2.2, -1.55), color="accent", width=style.CURVE)
    c.label((-2.2, -1.9), "\\mathbf{M}", pos="right", color="accent")


def currents(c):
    """Out of the page on the left of the rim, into the page on the right, the size growing with sin(theta)."""
    for deg in MARKS + [180 - m for m in MARKS if m != 90]:
        t = math.radians(deg)
        s = 0.05 + 0.03 * math.sin(t)
        for side in (-1, 1):
            p = (side * math.sin(t), math.cos(t))
            c.circle(p, s, color="accent", width=style.VECTOR, fill="white")
            if side < 0:
                c.circle(p, 0.012, color=None, fill="accent")
            else:
                d = s * 0.62
                c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color="accent", width=style.VECTOR)
                c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color="accent", width=style.VECTOR)


def charges(c):
    for deg in (0, 36, -36, 72, -72):
        t = math.radians(deg)
        plus(c, (math.sin(t), math.cos(t)), 0.075)
        minus(c, (math.sin(t), -math.cos(t)), 0.075)


ALT = ("Two square drawings of a shaded circle, a sphere magnetized upward, with a short upward accent arrow M in a "
       "corner. Outside the sphere the two drawings have the same lines: loops leave the upper half, bulge out to the "
       "left and right, and return to the lower half, with arrows pointing down where they cross the horizontal "
       "through the centre, and a line up the axis above and below. (a) The lines of B: each loop goes on into the "
       "sphere and runs straight up through it, so that every line closes on itself; the vertical lines inside "
       "point up and are marked two thirds mu zero M. Small accent circles round the rim mark the bound current M "
       "sine theta: dots, out of the page, on the left half of the rim, crosses, into the page, on the right half, "
       "the largest at the equator and smaller toward the poles. (b) The lines of H: inside, a few straight vertical "
       "lines, half as dense as the lines of B in (a), run from the upper surface down to the lower surface, with "
       "arrows pointing down, and are marked minus M over 3. Plus signs round the upper half of the rim mark the "
       "magnetic charge plus M cosine theta, and minus signs round the lower half mark minus M cosine theta.")


@figure("e4-03-magnetized-sphere", size=(FULL, 2.8), panels=2, alt=ALT)
def magnetized_sphere(a, b):
    for c in (a, b):
        c.view(-WIN, WIN, -WIN, WIN)
        ball(c)
        outside(c)
    # (a) B inside: up
    for rho in [0.0] + RHO_B:
        for s in ((1,) if rho == 0 else (1, -1)):
            h = math.sqrt(1 - rho * rho)
            a.segment((s * rho, -h), (s * rho, h), color="ink", width=style.VECTOR)
            head(a, (s * rho, 0.3), (0, 1))
    a.label((0, -0.45), "\\tfrac23\\mu_0\\mathbf{M}", pos="center", size="footnotesize", halo=True)
    a.label((1.45, 1.55), "\\mathbf{B}", pos="right")
    currents(a)
    a.label((1.0, -0.62), "M\\sin\\theta", pos="right", color="accent", gap=4, halo=True)
    # (b) H inside: down
    for rho in [0.0] + RHO_H:
        for s in ((1,) if rho == 0 else (1, -1)):
            h = math.sqrt(1 - rho * rho)
            b.segment((s * rho, h), (s * rho, -h), color="ink", width=style.VECTOR)
            head(b, (s * rho, 0.3), (0, -1))
    b.label((0, -0.45), "-\\mathbf{M}/3", pos="center", size="footnotesize", halo=True)
    b.label((1.45, 1.55), "\\mathbf{H}", pos="right")
    charges(b)
    b.label((0.85, 0.85), "+M\\cos\\theta", pos="above right", color="accent", gap=2, halo=True)
    b.label((0.85, -0.85), "-M\\cos\\theta", pos="below right", gap=2, halo=True)
    for c in (a, b):
        m_key(c)
    a.caption = "lines of $\\mathbf{B}$"
    b.caption = "lines of $\\mathbf{H}$"
