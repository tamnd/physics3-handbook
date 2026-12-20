"""E1, Chapter 9, fig:mmt-bhm. A short bar magnet (length 2a, radius a) magnetized upward with a uniform M, and its
three fields in a plane through the axis. (a) B, from the flux function of the sheet of bound current (psi_cyl): the
lines are closed, and inside the magnet B points up, from S to N. (b) H = B/mu_0 - M, traced from the north face
along H on a grid (FieldGrid): outside H = B/mu_0; inside, H points down, against M and B. Its lines begin on the
north face and end on the south face; the lines that leave the window have mirror partners that come from below
(mirrored). (c) M: uniform inside, zero outside. In units where mu_0 M = 1, B_z = 0.71 and mu_0 H_z = -0.29 at the
centre (assert): the field B inside is less than mu_0 M because H points the other way."""

import math

import numpy as np
from _e1_09 import FieldGrid, b_heads, bz_axis_cyl, clip_box, heads, magnet, psi_cyl, psi_lines, trace

from phb.figlib import FULL, figure, style

R, H = 0.5, 1.0
BOX = (-1.55, 1.55, -1.6, 1.6)


def psi(r, z):
    return psi_cyl(r, z, R, H, n=40)


def inside(x, y):
    return abs(x) < R and abs(y) < H / 2


GRID = FieldGrid(psi, 1.8, (-1.9, 1.9), dr=0.01, inside=inside, mz=1.0)
BZ0 = bz_axis_cyl(0.0, R, H)
assert abs(BZ0 - 1 / math.sqrt(2)) < 1e-9 and abs(GRID.b(0.012, 0.0)[1] - BZ0) < 2e-3
assert GRID.h(0.012, 0.0)[1] < -0.28


def h_lines():
    out = []
    for xs in (0.08, 0.2, 0.33, 0.45):
        for sgn in (1, -1):
            for dy in (0.012, -0.012):
                start = (sgn * xs, H / 2 + dy)

                def keep(x, y):
                    if not (BOX[0] - 0.3 <= x <= BOX[1] + 0.3 and BOX[2] - 0.3 <= y <= BOX[3] + 0.3):
                        return False
                    return not (abs(x) < R + 0.005 and abs(y + H / 2) < 0.012)
                pts = trace(GRID.h, start, h=0.008, nmax=900, keep=keep)
                out.append(pts)
    return out


def mirrored(lines):
    """The lines that leave the window have partners that come from below and end on the south face: H_z is even
    and H_x odd in y, so the mirror image (x, -y) of a line, run backwards, is again a line along H."""
    out = list(lines)
    for pts in lines:
        x, y = pts[-1]
        if not (BOX[0] < x < BOX[1] and BOX[2] < y < BOX[3]):
            out.append([(px, -py) for px, py in reversed(pts)])
    return out


HL = mirrored(h_lines())
assert len(HL) > 16

ALT = ("Three drawings of the same short bar magnet, north end up. (a) The B lines form closed loops: up through the "
       "magnet and round the outside. (b) The H lines start on the north face and end on the south face. Outside "
       "they follow the B lines; inside the magnet they point down. (c) M is a set of equal arrows pointing up inside "
       "the magnet, and zero outside.")


@figure("e1-09-bhm", size=(FULL, 2.2), panels=3, alt=ALT)
def bhm(a, b, c):
    for cv in (a, b, c):
        cv.view(*BOX)
        magnet(cv, -R, -H / 2, R, H / 2, north_up=True, labels=False, layer=1, k=0.8)
    levs = [float(psi(R * (i + 0.5) / 5, 0.0)) for i in range(5)]
    for pts in psi_lines(psi, levs, (0, BOX[1] + 0.2), (BOX[2] - 0.2, BOX[3] + 0.2), n=(120, 150)):
        for piece in clip_box(pts, BOX):
            a.path(piece, color="accent", width=style.VECTOR)
        b_heads(a, pts, psi, fracs=(0.3, 0.8), box=BOX)
    a.caption = r"$\mathbf{B}$"
    for pts in HL:
        for piece in clip_box(pts, BOX):
            b.path(piece, color="ink", width=style.VECTOR)
        part = max(clip_box(pts, BOX), key=len)
        heads(b, part, fracs=(0.5,), color="ink")
    b.caption = r"$\mathbf{H}$"
    for x in (-0.3, 0.0, 0.3):
        for y in (-0.3, 0.05):
            c.arrow((x, y), (x, y + 0.27), color="ink", width=style.VECTOR)
    c.caption = r"$\mathbf{M}$"
    for cv in (a, b, c):
        cv.label((R + 0.02, H / 2 - 0.18), "N", pos="right", math=False)
        cv.label((R + 0.02, -H / 2 + 0.18), "S", pos="right", math=False)
