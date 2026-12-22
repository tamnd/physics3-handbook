"""F3, Chapter 8, fig:ith-predict. Four closed surfaces for the reader to rank before reading on.

Four cuts in the plane, two by two, each in a window of 2.3 by 1.5 units, with the closed surface in the accent.
(A) A point charge +q at the centre of a small circle (a sphere), with eight radial field lines. (B) A square (a cube)
of half side 0.8 with the same charge off its centre, at (0.3, -0.2) of the half side, and its eight radial lines. (C)
A potato-shaped closed curve, r(t) = 0.42 + 0.06 cos 2t + 0.04 sin 3t about a point 1.17 units to the right of the
charge, which does not hold it (asserted); five radial lines of the charge, of which exactly two cross the potato
(asserted). (D) A bar magnet, its N half dark and its S half light, with a box round the N end only; the lines of
the field of the pole model (a source at the N end, a sink at the S end, field 1/r^2) leave the N end and come back
to the S end, found by Runge-Kutta steps, and two lines run inside the magnet from S to N so that each line closes.
No numbers; the letters A, B, C and D name the surfaces.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

WX, WY = 1.15, 0.75                                        # the half sizes of each window
OFF = {"A": (0.0, 1.75), "B": (2.6, 1.75), "C": (0.0, 0.0), "D": (2.6, 0.0)}


def ray_end(p, ang, box=(WX, WY)):
    """The end of the ray from p at the angle ang (degrees), where it leaves the window."""
    d = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
    ts = []
    for k in range(2):
        if abs(d[k]) > 1e-12:
            ts += [(box[k] - p[k]) / d[k], (-box[k] - p[k]) / d[k]]
    return p + min(t for t in ts if t > 0) * d


def inside(poly, p):
    """Is p inside the closed polygon poly (even-odd rule)?"""
    x, y = p
    n, ins = len(poly), False
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            ins = not ins
    return ins


QC = np.array([-0.75, 0.0])                                 # the charge of panel C
PC = np.array([0.42, 0.2])                                  # the centre of the potato
t = np.linspace(0, 2 * math.pi, 241)[:-1]
rp = 0.42 + 0.06 * np.cos(2 * t) + 0.04 * np.sin(3 * t)
rot = math.radians(20.0)
POTATO = PC + np.stack([rp * np.cos(t + rot), 0.8 * rp * np.sin(t + rot)], axis=1)
RAYS_C = (-52.0, -28.0, -4.0, 20.0, 44.0)
assert not inside(POTATO, QC)
CROSS = []
for ang in RAYS_C:
    end = ray_end(QC, ang)
    CROSS.append(any(inside(POTATO, QC + s * (end - QC)) for s in np.linspace(0, 1, 801)))
assert sum(CROSS) == 2

NP, SP = np.array([0.62, 0.0]), np.array([-0.62, 0.0])     # the poles of the magnet of panel D
ML, MH = 0.8, 0.17                                          # half length and half height of the magnet


def bfield(p):
    d1, d2 = p - NP, p - SP
    return d1 / np.linalg.norm(d1) ** 3 - d2 / np.linalg.norm(d2) ** 3


def trace(p, h=0.006, nmax=3000):
    pts = [p]
    for _ in range(nmax):
        def f(q):
            b = bfield(q)
            return b / np.linalg.norm(b)
        k1 = f(p)
        k2 = f(p + h / 2 * k1)
        k3 = f(p + h / 2 * k2)
        k4 = f(p + h * k3)
        p = p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(p)
        if np.linalg.norm(p - SP) < 0.05 or abs(p[0]) > WX or abs(p[1]) > WY:
            break
    return np.array(pts)


D_LINES = []
for ang in (25.0, 55.0, 95.0, 140.0):
    for s in (1, -1):
        a = math.radians(s * ang)
        D_LINES.append(trace(NP + 0.06 * np.array([math.cos(a), math.sin(a)])))
assert all(np.linalg.norm(ln[-1] - SP) < 0.06 or abs(ln[-1][0]) >= WX or abs(ln[-1][1]) >= WY for ln in D_LINES)
BOX_D = (0.3, 1.05, -0.45, 0.45)                            # the box round the N end: x0, x1, y0, y1
assert BOX_D[0] > 0 and BOX_D[0] < ML < BOX_D[1]           # it cuts the magnet between the poles, S stays out

ALT = ("Four small drawings, labelled A to D. A: a point charge plus q at the centre of a small circle, with eight "
       "straight field lines going out from it. B: the same charge inside a square, off its centre, down and to the "
       "right, with its eight straight lines. C: the charge on the left and, to its right, a closed curve shaped "
       "like a potato that does not hold the charge; of five straight lines from the charge, two pass through the "
       "potato. D: a bar magnet lying flat, its right half the north pole N, dark, and its left half the south pole "
       "S, light. A box surrounds the north end only; the south end is outside it. Curved field lines leave the "
       "north end and loop round to the south end, and two lines inside the magnet run from S to N. The closed "
       "surfaces are drawn in the accent colour. There are no numbers.")


@figure("f3-08-predict", size=(WIDE, 3.0), alt=ALT)
def predict(c):
    def sh(name, p):
        return np.asarray(p, float) + OFF[name]

    def charge(name, p, pos):
        c.point(sh(name, p), r=2.4)
        c.label(sh(name, p), "+q", pos=pos, gap=1.5, halo=True)

    for name in OFF:
        x0, y0 = OFF[name]
        c.label((x0 - WX + 0.02, y0 + WY - 0.02), f"\\mathrm{{{name}}}", pos="below right", gap=0.5)
    # A
    q = np.zeros(2)
    for k in range(8):
        ang = 22.5 + 45 * k
        d = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        c.path([sh("A", q + 0.2 * d), sh("A", q + 0.68 * d)], color="ink", width=style.CONSTR, arrow="->")
    c.circle(sh("A", q), 0.42, color="accent", width=style.CURVE)
    charge("A", q, "below")
    # B
    q = np.array([0.24, -0.16])
    for k in range(8):
        ang = 22.5 + 45 * k
        d = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        c.path([sh("B", q + 0.2 * d), sh("B", q + 0.95 * d)], color="ink", width=style.CONSTR, arrow="->")
    hs = 0.55
    c.polygon([sh("B", p) for p in ((-hs, -hs), (hs, -hs), (hs, hs), (-hs, hs))], color="accent", width=style.CURVE)
    charge("B", q, "below")
    # C
    for ang in RAYS_C:
        end = ray_end(QC, ang)
        d = (end - QC) / np.linalg.norm(end - QC)
        c.path([sh("C", QC + 0.12 * d), sh("C", end)], color="ink", width=style.CONSTR)
        c.path([sh("C", QC + 0.40 * d), sh("C", QC + 0.46 * d)], color="ink", width=style.CONSTR, arrow="->")
    c.path([sh("C", p) for p in POTATO], color="accent", width=style.CURVE, closed=True)
    charge("C", QC, "left")
    # D
    for ln in D_LINES:
        c.path([sh("D", p) for p in ln], color="ink", width=style.CONSTR, layer=0)
        i = len(ln) // 2
        c.path([sh("D", ln[i]), sh("D", ln[i + 4])], color="ink", width=style.CONSTR, arrow="->", layer=0)
    c.polygon([sh("D", p) for p in ((0, -MH), (ML, -MH), (ML, MH), (0, MH))], fill=tint("ink", 0.45), color="ink",
              width=style.VECTOR)
    c.polygon([sh("D", p) for p in ((-ML, -MH), (0, -MH), (0, MH), (-ML, MH))], fill=tint("ink", 0.88), color="ink",
              width=style.VECTOR)
    for y in (-0.105, 0.105):
        c.path([sh("D", (-0.55, y)), sh("D", (0.55, y))], color="ink", width=style.CONSTR)
        c.path([sh("D", (-0.1, y)), sh("D", (0.0, y))], color="ink", width=style.CONSTR, arrow="->")
    c.label(sh("D", (0.4, 0)), "\\mathrm{N}", pos="center", color="white")
    c.label(sh("D", (-0.4, 0)), "\\mathrm{S}", pos="center")
    x0b, x1b, y0b, y1b = BOX_D
    c.polygon([sh("D", p) for p in ((x0b, y0b), (x1b, y0b), (x1b, y1b), (x0b, y1b))], color="accent",
              width=style.CURVE)
