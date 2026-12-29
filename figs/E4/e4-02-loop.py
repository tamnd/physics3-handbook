"""E4, Chapter 2, fig:mpl-loop. A loop of current and a pair of charges with the same far field.

Units of d, the distance between the charges of (b); the window is |x|, |z| <= 3.2 d, as in fig:mpl-dipole.
(a) A circular loop of radius b = d/2 in the plane z = 0, cut through its axis: the current comes out of the page at
x = -b and goes in at x = +b, so it runs counterclockwise seen from above and m = I pi b^2 points up. The lines of B are
the level curves of the flux function rho A_phi (_e4_02b.loop_flux, with the elliptic integrals), in units of
mu0 m / 4 pi, at the levels 1/C for C = 0.75, 1.5, 2, 2.75, 4, 6 and 10 d, and the axis; far out each is the dipole
line r = C sin^2(theta). They go up through the loop and come back down outside it, and close round the wire.
The point P is at (1.75, 2.1) d; the two grey lines from P to the wire bound the solid angle Omega of the loop seen
from P (accent tint). P is above the plane of the loop, on the side that m points to, so Omega > 0.
(b) +q at z = d/2 and -q at z = -d/2, p = qd up: the level curves of psi = cos(theta_-) - cos(theta_+) at the levels
d/C for the same C, as in fig:mpl-dipole (b), and the axis between the charges, where E points down, against p.
Asserted: far out the two flux functions agree to 1 % on the line C = 10 d; the field at the centre of the loop points
up and the field midway between the charges points down; Omega seen from P is positive (P above the loop).
"""

import math

from _e4_02 import keep, mid_arrow, stokes
from _e4_02b import flux_field, head, loop_flux
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

CS = [0.75, 1.5, 2.0, 2.75, 4.0, 6.0, 10.0]
BOX = (-3.2, 3.2, -3.2, 3.2)
B = 0.5
PSI_A = loop_flux(B)
FA = flux_field(PSI_A)
PAIR = [(1.0, 0.5), (-1.0, -0.5)]
PSI = stokes(PAIR)
P = (1.75, 2.1)


def psi_b(x, z):
    return -PSI(x, z)


th = math.radians(60)
r = 10 * math.sin(th) ** 2
assert abs(PSI_A(r * math.sin(th), r * math.cos(th)) * 10 - 1) < 0.01
assert abs(psi_b(r * math.sin(th), r * math.cos(th)) * 10 - 1) < 0.01
assert FA(0.0001, 0.0)[1] > 0 and FA(0.0001, 0.2)[1] > 0
EZ_MID = sum(q * (0 - z0) / abs(0 - z0) ** 3 for q, z0 in PAIR)
assert EZ_MID < 0
assert P[1] > 0
OMEGA_P = math.degrees(math.atan2(P[1], P[0] - B) - math.atan2(P[1], P[0] + B))
assert OMEGA_P > 0


def inside(x, z):
    return abs(x) <= 3.2 and abs(z) <= 3.2


def wire(c, x, out):
    c.circle((x, 0), 0.1, color="ink", width=style.VECTOR, fill="white")
    if out:
        c.point((x, 0), color="ink", r=1.0)
    else:
        d = 0.1 / math.sqrt(2)
        c.segment((x - d, -d), (x + d, d), color="ink", width=style.VECTOR)
        c.segment((x - d, d), (x + d, -d), color="ink", width=style.VECTOR)


def arrow_at(C, side):
    if C <= 3.0:
        return (side * C, 0.0)
    t = math.asin(math.sqrt(2.6 / C))
    return (side * 2.6 * math.sin(t), 2.6 * math.cos(t))


ALT = ("Two square drawings of field lines in a plane through a vertical axis. (a) A loop of wire cut through its "
       "axis shows as two small circles on a horizontal line, the left one with a dot, the right one with a cross; "
       "an accent arrow m points up between them. Ink lines go up through the loop, bulge out to the left and right "
       "and come back down outside it, each closing round one side of the wire. From a point P at the upper right, "
       "two grey lines go to the two sides of the wire and bound a lightly shaded wedge, the solid angle Omega. "
       "(b) A plus charge a little above the centre and a minus charge a little below it, with an accent arrow p "
       "pointing up beside them. Far out the lines are the same as in (a); near the charges they run from the plus "
       "charge to the minus charge, with an arrow down along the short line between them.")


@figure("e4-02-loop", size=(FULL, 2.55), panels=2, alt=ALT)
def loop(a, b):
    for c in (a, b):
        c.view(*BOX)
    # (a) the loop
    a.polygon([P, (-B, 0.0), (B, 0.0)], fill=tint("accent", 0.86), color=None, layer=0)
    for x in (-B, B):
        a.segment(P, (x, 0.0), color="muted", width=style.CTRL)
    near = lambda x, z: math.hypot(abs(x) - B, z) > 0.16
    for C in CS:
        for p in keep(ph.contour(PSI_A, BOX, 1.0 / C, n=240), lambda x, z: near(x, z) and inside(x, z)):
            a.path(p, color="ink", width=style.VECTOR)
            side = 1 if p[:, 0].mean() > 0 else -1
            head(a, p, FA, arrow_at(C, side))
    for z0, z1 in ((-3.2, -0.45), (0.45, 3.2)):
        a.segment((0, z0), (0, z1), color="ink", width=style.VECTOR)
    a.segment((0, 2.2), (0, 2.21), color="ink", width=style.VECTOR, arrow="->")
    a.segment((0, -2.21), (0, -2.2), color="ink", width=style.VECTOR, arrow="->")
    a.arrow((0, -0.5), (0, 0.5), color="accent", width=style.CURVE)
    a.label((-0.04, 0.5), "\\mathbf{m}", pos="left", color="accent", halo=True)
    wire(a, -B, True)
    wire(a, B, False)
    a.label((B + 0.1, -0.12), "I", pos="below right", size="footnotesize", halo=True)
    a.point(P, "P", pos="above right", r=1.9)
    a.label((P[0] - 0.05, P[1] - 0.55), "\\Omega", pos="center", color="accent", halo=True)
    a.caption = "a loop of current $I$"

    # (b) the two charges
    far = lambda x, z: math.hypot(x, z - 0.5) > 0.2 and math.hypot(x, z + 0.5) > 0.2
    charges = [(q, 0.0, z) for q, z in PAIR]
    for C in CS:
        for p in keep(ph.contour(psi_b, BOX, 1.0 / C, n=240), far):
            b.path(p, color="ink", width=style.VECTOR)
            side = 1 if p[:, 0].mean() > 0 else -1
            mid_arrow(b, p, charges, at=arrow_at(C, side))
    for z0, z1 in ((-3.2, -0.62), (0.62, 3.2)):
        b.segment((0, z0), (0, z1), color="ink", width=style.VECTOR)
    b.segment((0, 2.2), (0, 2.21), color="ink", width=style.VECTOR, arrow="->")
    b.segment((0, -2.21), (0, -2.2), color="ink", width=style.VECTOR, arrow="->")
    b.segment((0, 0.38), (0, -0.38), color="ink", width=style.VECTOR, arrow="->")
    ph.charge(b, (0, 0.5), 1, r=0.13)
    ph.charge(b, (0, -0.5), -1, r=0.13)
    b.label((0.12, 0.6), "+q", pos="above right", size="footnotesize", halo=True)
    b.label((0.12, -0.6), "-q", pos="below right", size="footnotesize", halo=True)
    b.arrow((-0.95, -0.35), (-0.95, 0.35), color="accent", width=style.CURVE)
    b.label((-0.95, 0.0), "\\mathbf{p}", pos="left", color="accent", halo=True)
    b.caption = "charges $\\pm q$"
