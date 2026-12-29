"""E4, Chapter 2, fig:mpl-contact. The field at the source: a loop, a pair of charges, and the cloud of hydrogen.

The window of (a) and (b) is |x| <= 2.75, |z| <= 1.45 in units of R, the radius of the disc in the plane z = 0;
(c) is narrower, |x| <= 1.75, at the same scale.
(a) A loop of radius b = 0.85 R in the plane z = 0, m up (the current out of the page at x = -b, in at x = +b). The
lines of B are the level curves of rho A_phi (_e4_02b.loop_flux) at the levels 1/C, C = 1.1 and 2.5 R, and the axis:
each of them crosses the plane outside the disc, going down, at x = 1.33 and 2.6 R (grey arrows), and inside the
loop, going up, at x = 0.64 and 0.47 R (accent arrows). The lines that cross the plane twice inside the disc, down and up, carry no net flux
through it and are not drawn. The flux down outside the disc, mu0 m / 2R, comes up through it.
(b) +q at z = d/2 and -q at z = -d/2, d = 0.7 R, p up: the level curves of (cos(theta_-) - cos(theta_+))/d at 1/C for
the same two C, which cross the plane outside the disc going down (grey arrows), and for C = 0.46, 0.69 and 0.92 R,
which run from +q down to -q and cross the plane inside the disc at x = sqrt(C^2 - d^2/4), also down (accent arrows),
against p; and the axis between the charges.
(c) The 1s cloud of hydrogen, of density exp(-2r/a0)/(pi a0^3), drawn as grey rings whose tint follows the density
at their radius, a0 = 0.75 R; the proton at the centre with its moment m_p (accent) and the dipole lines
r = C sin^2(theta) of its field (thin) for C = 0.8, 1.35 and 2.2 R.
Asserted: on each drawn line of (a) the field points down at the outer crossing and up at the inner one, and the inner
crossing is inside the loop; in (b) all the crossings point down and those of the small C are inside the disc.
"""

import math

import numpy as np

from _e4_02 import keep, stokes
from _e4_02b import flux_field, loop_flux
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BOX = (-2.75, 2.75, -1.45, 1.45)
RD, BL, D, A0 = 1.0, 0.85, 0.7, 0.75
CS = [1.1, 2.5]
CIN = [0.46, 0.69, 0.92]
PSI_A = loop_flux(BL)
FA = flux_field(PSI_A)
PAIR = [(1.0, D / 2), (-1.0, -D / 2)]
PSI = stokes(PAIR)


def psi_b(x, z):
    return -PSI(x, z) / D


def e_pair(x, z):
    ex = ez = 0.0
    for q, z0 in PAIR:
        r3 = math.hypot(x, z - z0) ** 3
        ex += q * x / r3
        ez += q * (z - z0) / r3
    return ex, ez


def crossings(p):
    """The points where the polyline p crosses z = 0."""
    out = []
    for u, v in zip(p[:-1], p[1:]):
        if u[1] == 0 or u[1] * v[1] < 0:
            t = u[1] / (u[1] - v[1])
            out.append(u + t * (v - u))
    return out


def inside(x, z):
    return BOX[0] <= x <= BOX[1] and BOX[2] <= z <= BOX[3]


def lines(f, levels, ok):
    out = []
    for lev in levels:
        out += keep(ph.contour(f, BOX, lev, n=260), lambda x, z: ok(x, z) and inside(x, z))
    return out


near_wire = lambda x, z: math.hypot(abs(x) - BL, z) > 0.1
LINES_A = lines(PSI_A, [1 / C for C in CS], near_wire)
for p in LINES_A:
    for q in crossings(p):
        bz = FA(q[0], 0.0)[1]
        assert (bz < 0 and abs(q[0]) > RD) or (bz > 0 and abs(q[0]) < BL)
far_q = lambda x, z: math.hypot(x, z - D / 2) > 0.12 and math.hypot(x, z + D / 2) > 0.12
LINES_B = lines(psi_b, [1 / C for C in CS], far_q)
LINES_BIN = lines(psi_b, [1 / C for C in CIN], far_q)
for p in LINES_B + LINES_BIN:
    for q in crossings(p):
        assert e_pair(q[0], 0.0)[1] < 0
for C in CIN:
    assert math.sqrt(C * C - D * D / 4) < RD


def cross_arrow(c, q, d, color):
    v = np.array(d) / math.hypot(*d) * 0.13
    c.path([q - v, q + v], color=color, width=style.CTRL, arrow="->")


def plane(c):
    c.segment((BOX[0], 0), (BOX[1], 0), color="muted", width=style.CTRL)
    c.segment((-RD, 0), (RD, 0), color=tint("accent", 0.75), width=1.6, layer=0)
    c.segment((0, -1.15), (RD, -1.15), color="muted", width=style.CTRL, arrow="<->")
    c.segment((RD, -0.1), (RD, -1.3), color="muted", width=style.CONSTR, dash="dashed")
    c.label((RD / 2, -1.15), "R", pos="below", color="muted", size="footnotesize")


def wire(c, x, out):
    c.circle((x, 0), 0.08, color="ink", width=style.VECTOR, fill="white")
    if out:
        c.point((x, 0), color="ink", r=0.8)
    else:
        d = 0.08 / math.sqrt(2)
        c.segment((x - d, -d), (x + d, d), color="ink", width=style.CTRL)
        c.segment((x - d, d), (x + d, -d), color="ink", width=style.CTRL)


ALT = ("Three drawings side by side, each cut through a vertical axis, with a horizontal plane across the middle and "
       "a disc of radius R marked on it. (a) A small loop at the centre, its wire shown as two small circles inside "
       "the disc. Ink field lines go up through the loop, out and round, and down through the plane outside the "
       "disc; grey arrows point down where the lines cross the plane outside the disc, and accent arrows point up "
       "where they cross inside the loop. (b) A plus charge just above the plane and a minus charge just below it. "
       "The outer lines cross the plane outside the disc going down, with grey arrows; the short lines from the "
       "plus to the minus charge cross the disc going down too, with accent arrows. (c) A round grey cloud, darkest "
       "at the centre and fading outward, with the proton at the centre, an accent arrow m p pointing up, a few "
       "thin dipole lines over the cloud, and the Bohr radius a0 marked.")


@figure("e4-02-contact", size=(FULL, 1.75), panels=3, ratios=(5.5, 5.5, 3.5), alt=ALT)
def contact(a, b, c):
    a.view(*BOX)
    b.view(*BOX)
    c.view(-1.75, 1.75, BOX[2], BOX[3])
    # (a) the loop
    plane(a)
    for p in LINES_A:
        a.path(p, color="ink", width=style.VECTOR)
        for q in crossings(p):
            cross_arrow(a, q, FA(q[0], 0.0), "muted" if abs(q[0]) > RD else "accent")
    a.segment((0, BOX[2]), (0, BOX[3]), color="ink", width=style.VECTOR)
    cross_arrow(a, np.array([0.0, 0.0]), (0, 1), "accent")
    wire(a, -BL, True)
    wire(a, BL, False)
    a.label((-0.05, 0.3), "\\mathbf{m}", pos="above left", color="accent", halo=True)
    a.caption = "a small loop"

    # (b) the charges
    plane(b)
    for p in LINES_B + LINES_BIN:
        b.path(p, color="ink", width=style.VECTOR)
        for q in crossings(p):
            cross_arrow(b, q, e_pair(q[0], 0.0), "muted" if abs(q[0]) > RD else "accent")
    for z0, z1 in ((BOX[2], -D / 2 - 0.12), (D / 2 + 0.12, BOX[3])):
        b.segment((0, z0), (0, z1), color="ink", width=style.VECTOR)
    b.segment((0, D / 2 - 0.1), (0, -D / 2 + 0.1), color="ink", width=style.VECTOR)
    cross_arrow(b, np.array([0.0, 0.0]), (0, -1), "accent")
    ph.charge(b, (0, D / 2), 1, r=0.1)
    ph.charge(b, (0, -D / 2), -1, r=0.1)
    b.label((0.05, 0.75), "\\mathbf{p}", pos="above right", color="accent", halo=True)
    b.arrow((0.0, 0.5), (0.0, 1.0), color="accent", width=style.VECTOR)
    b.caption = "two charges"

    # (c) the cloud of hydrogen
    rs = np.linspace(1.45, 0.03, 50)
    for r in rs:
        k = 1 - 0.85 * math.exp(-2 * r / A0)
        c.circle((0, 0), float(r), color=None, fill=tint("muted", k), layer=0)
    for C in (0.8, 1.35, 2.2):
        for side in (1, -1):
            t = np.linspace(0.02, math.pi - 0.02, 300)
            rr = C * np.sin(t) ** 2
            pts = np.stack([side * rr * np.sin(t), rr * np.cos(t)], axis=1)
            for p in keep([pts], lambda x, z: x * x + z * z > 0.1 and abs(x) <= 1.75 and inside(x, z)):
                c.path(p, color="ink", width=style.CONSTR)
    c.point((0, 0), color="accent", r=1.6)
    c.arrow((0, 0.05), (0, 0.5), color="accent", width=style.CURVE)
    c.label((0.03, 0.42), "\\mathbf{m}_\\mathrm{p}", pos="above right", color="accent", halo=True)
    c.segment((0, -1.15), (A0, -1.15), color="ink", width=style.CTRL, arrow="<->")
    c.label((A0 / 2, -1.15), "a_0", pos="below", size="footnotesize", halo=True)
    c.caption = "the hydrogen atom"
