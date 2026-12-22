"""F3, Chapter 8, fig:ith-opening. A small magnet in a closed box: the flux out of each face, and their sum, zero.

A point dipole of the moment m = 0.25 A m^2, tilted by 30 degrees from +z toward +x, sits at (1.5, 0.5, -1.0) cm
inside the cube -5 cm <= x, y, z <= 5 cm, with the field B = (mu0/4pi)(3(m.r^)r^ - m)/r^3. (a) The cube in an oblique
view (x to the right, z up, y into the page), with the plane y = 0.5 cm through the dipole as a light square. The
field lines in that plane are the curves r = L sin^2(theta), theta measured from m, for six values of L on each side
of m (the tangent of each is checked against B); they are drawn inside the cube, thin, with arrows from the north
end round to the south end, and some of them reach the faces. The magnet is a short bar along m with its north half
dark and N beside it. (b) The six faces unfolded as a cross, each with its outward flux in microwebers from the
midpoint rule on a 400 x 400 grid: +x 1.025, -x -0.290, +y 0.016, -y 0.013, +z 0.642, -z -1.406 (asserted to 0.002).
The top and right faces are in the accent, the front and back (flux near zero, under 0.02) white, the bottom and
left (negative) grey. The sum is 0.000 microwebers (|sum| <
1e-3 asserted); out of the box 1.70 and into it -1.70 (asserted). On the top face B_z runs from about -15 to 212 uT,
on the bottom face from about -35 to 716 uT (asserted, not printed).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

MU = 1e-7                                       # mu0 / 4 pi
TILT = math.radians(30.0)
M = 0.25 * np.array([math.sin(TILT), 0.0, math.cos(TILT)])
P0 = np.array([0.015, 0.005, -0.010])           # m
HALF_SIDE = 0.05
N = 400


def field(x, y, z):
    """B of the point dipole at P0 (tesla), for arrays of points in metres."""
    rx, ry, rz = x - P0[0], y - P0[1], z - P0[2]
    r = np.sqrt(rx * rx + ry * ry + rz * rz)
    md = (M[0] * rx + M[1] * ry + M[2] * rz) / r
    return [MU * (3 * md * q / r - mk) / r ** 3 for q, mk in zip((rx, ry, rz), M)]


u = (np.arange(N) + 0.5) / N * 2 * HALF_SIDE - HALF_SIDE
U, V = np.meshgrid(u, u, indexing="ij")
DA = (2 * HALF_SIDE / N) ** 2
FLUX = {}
BZ = {}
for ax in range(3):
    others = [k for k in range(3) if k != ax]
    for s in (1, -1):
        co = [None, None, None]
        co[ax], co[others[0]], co[others[1]] = np.full_like(U, s * HALF_SIDE), U, V
        b = field(*co)
        name = ("+" if s > 0 else "-") + "xyz"[ax]
        FLUX[name] = float(s * b[ax].sum() * DA * 1e6)       # microwebers
        if ax == 2:
            BZ[name] = (float(b[2].min() * 1e6), float(b[2].max() * 1e6))
TEXT = {"+x": 1.025, "-x": -0.290, "+y": 0.016, "-y": 0.013, "+z": 0.642, "-z": -1.406}
for k, v in TEXT.items():
    assert abs(FLUX[k] - v) < 0.002, (k, FLUX[k])
TOTAL = sum(FLUX.values())
assert abs(TOTAL) < 1e-3
assert round(sum(v for v in FLUX.values() if v > 0), 2) == 1.70
assert round(sum(v for v in FLUX.values() if v < 0), 2) == -1.70
assert -16 < BZ["+z"][0] < -14 and 211 < BZ["+z"][1] < 214
assert -36 < BZ["-z"][0] < -33 and 715 < BZ["-z"][1] < 718

# the field lines in the plane y = 0.5 cm, which holds the dipole and m: r = L sin^2(theta) about the dipole
UM = np.array([math.sin(TILT), math.cos(TILT)])             # m in the (x, z) plane
WM = np.array([UM[1], -UM[0]])                              # m turned a quarter turn clockwise
C0 = np.array([1.5, -1.0])                                  # the dipole in the plane (cm)
LS = (1.7, 2.8, 4.3, 6.5, 10.0, 18.0)
R_MIN = 1.05                                                # the lines start outside the drawn magnet


def line(L, side, n=600):
    """Points (cm, in the plane) of the line r = L sin^2(theta) on one side of m, with theta from 0 to pi."""
    t = np.linspace(1e-3, math.pi - 1e-3, n)
    r = L * np.sin(t) ** 2
    pts = C0 + r[:, None] * (np.cos(t)[:, None] * UM + side * np.sin(t)[:, None] * WM)
    return pts, r


for L in LS:                                                # each line is tangent to B
    for side in (1, -1):
        pts, r = line(L, side, 401)
        d = np.gradient(pts, axis=0)
        bx, _, bz = field(pts[:, 0] / 100, np.full(len(pts), 0.005), pts[:, 1] / 100)
        cross = (d[:, 0] * bz - d[:, 1] * bx) / np.hypot(*d.T) / np.hypot(bx, bz)
        assert np.max(np.abs(cross[5:-5])) < 2e-3
        dot = d[:, 0] * bx + d[:, 1] * bz                   # B runs the way theta grows, from N round to S
        assert np.all(dot[5:-5] > 0)

K, ANG = 0.42, math.radians(35.0)                            # the oblique view: y goes into the page


def ob(x, y, z):
    return np.array([x + K * y * math.cos(ANG), z + K * y * math.sin(ANG)])


ALT = ("(a) A cube drawn in an oblique view, with a small bar magnet inside it, a little off the centre and tilted "
       "30 degrees from the vertical toward the right, its north half dark and marked N. Thin field lines in the "
       "plane through the magnet loop from the north end round to the south end; the small loops stay inside the "
       "box and the large ones run out to the faces, mostly the top, the bottom, the left and the right. (b) The six "
       "faces of the cube unfolded as a cross, each with its outward flux in microwebers: right face +x 1.025, "
       "left face -x -0.290, back face +y 0.016, front face -y 0.013, top +z 0.642 and bottom -z -1.406. The top "
       "and the right face, with positive flux, are in the accent colour; the front and the back face, with flux "
       "near zero, are white; the left and the bottom face, with negative flux, are grey. A note says that the sum "
       "is 0.000 microwebers.")


@figure("f3-08-opening", size=(FULL, 2.75), panels=2, ratios=(1.0, 1.05), share=False, alt=ALT)
def opening(a, b):
    h = 5.0
    corners = {(i, j, k): ob(i * h, j * h, k * h) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)}
    hidden = (-1, 1, -1)                                    # the back lower left corner
    for p in corners:
        for q in corners:
            if p < q and sum(x != y for x, y in zip(p, q)) == 1:
                if hidden in (p, q):
                    a.path([corners[p], corners[q]], color="muted", width=style.CONSTR, dash="dashed")
                else:
                    a.path([corners[p], corners[q]], color="ink", width=style.VECTOR)
    yc = 0.5
    a.polygon([ob(-h, yc, -h), ob(h, yc, -h), ob(h, yc, h), ob(-h, yc, h)], fill=tint("muted", 0.93), color="light",
              width=style.CONSTR, layer=0)

    def inside(p):
        return abs(p[0]) <= h and abs(p[1]) <= h

    for L in LS:
        for side in (1, -1):
            pts, r = line(L, side)
            keep = (r >= R_MIN) & np.array([inside(p) for p in pts])
            pieces, cur = [], []
            for ok, p in zip(keep, pts):
                if ok:
                    cur.append(ob(p[0], yc, p[1]))
                elif cur:
                    pieces.append(cur)
                    cur = []
            if cur:
                pieces.append(cur)
            for piece in pieces:
                if len(piece) > 1:
                    a.path(piece, color="ink", width=style.CONSTR)
            # an arrowhead on the way out from the north end, where r first reaches min(0.6 L, 3.2)
            i = int(np.argmax(r >= min(0.6 * L, 3.2)))
            if keep[i] and keep[i + 3]:
                a.path([ob(pts[i][0], yc, pts[i][1]), ob(pts[i + 3][0], yc, pts[i + 3][1])], color="ink",
                       width=style.CONSTR, arrow="->")
    hl, hw = 0.85, 0.26                                     # the magnet: half length and half width (cm)
    for s0, s1, fill in ((0.0, hl, tint("ink", 0.25)), (-hl, 0.0, tint("ink", 0.8))):
        quad = [C0 + s0 * UM + hw * WM, C0 + s1 * UM + hw * WM, C0 + s1 * UM - hw * WM, C0 + s0 * UM - hw * WM]
        a.polygon([ob(p[0], yc, p[1]) for p in quad], fill=fill, color="ink", width=style.CONSTR)
    tip = C0 + hl * UM
    a.label(ob(tip[0], yc, tip[1]), "\\mathrm{N}", pos="above left", gap=4, halo=True)
    a.label(ob(h, 0, 0) + (K * h * math.cos(ANG), 0), "+x", pos="right", gap=2)
    a.label(ob(-h, -h, 0), "-x", pos="left", gap=2)
    a.label(ob(0, h, h), "+z", pos="above", gap=2)
    a.label(ob(0, -h, -h), "-z", pos="below", gap=2)
    a.caption = "the magnet in the box"

    assert [k for k, v in TEXT.items() if abs(v) <= 0.1] in (["+y", "-y"], ["-y", "+y"])
    assert all(abs(v) < 0.02 for k, v in TEXT.items() if k in ("+y", "-y"))
    cells = {"+z": (1, 2), "-x": (0, 1), "-y": (1, 1), "+x": (2, 1), "+y": (3, 1), "-z": (1, 0)}
    for name, (i, j) in cells.items():
        v = TEXT[name]
        fill = tint("accent", 0.6) if v > 0.1 else tint("muted", 0.7) if v < -0.1 else "white"
        b.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], fill=fill, color="ink", width=style.VECTOR)
        b.label((i + 0.06, j + 0.94), name, pos="below right", gap=0.5)
        b.label((i + 0.5, j + 0.4), f"{v:.3f}", pos="center")
    b.text((2.0, 3.0), "outward flux ($\\mu$Wb)", pos="above", gap=4)
    b.text((3.0, 0.5), "sum $= 0.000\\ \\mu$Wb", pos="center", color="accent")
    b.caption = "the six faces"
