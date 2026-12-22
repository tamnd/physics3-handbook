"""F3, Chapter 8, fig:ith-lab-setup. The set-up of @lab:ith-magnet-box, and how to find the sensor of the phone.

(a) A closed cardboard cube of side 10 cm in an oblique view (x to the right, z up, y into the page; the depth drawn
at 0.42 of its length, 35 degrees up). The edges behind, at the lower left, are dashed. Each of the three faces in
view, the top +z, the front -y and the right +x, carries the 25 centres of its cells of 2 cm (dots), at -4, -2, 0, 2
and 4 cm from the centre of the face. Inside, drawn dashed as seen through the cardboard: a cork standing on the
bottom at (1.5, 0.5) cm, and on it a disc magnet 10 mm across and 3 mm thick with its centre at (1.5, 0.5, -1.0) cm,
its axis tilted 30 degrees from +z toward +x (the angle marked), its north face shaded and marked N; it keeps 3 cm
from each face (asserted). On the top face a phone (7 cm by 14 cm) lies flat, screen up, along y, with the mark of
its sensor (accent) on the grid point (0, -2) cm; it hides the grid points under it, and its far end sticks out at
the back. The axes x, y, z stand beside the box; 10 cm is marked along the left edge of the front face, and 2 cm
between two neighbouring centres of its bottom row. (b) Finding the sensor, in the model of a point dipole: a magnet
with the moment m = 0.25 A m^2, held flat at h = 4 cm from the sensor with its axis toward it, moves along the phone by
x. Its field has the size |B| = (mu0/4pi) m sqrt(1 + 3 cos^2 theta)/r^3 with r = sqrt(x^2 + h^2) and cos theta = h/r
(solid curve, x from -60 to 60 mm; the panel caption names the point dipole; the field of the Earth, which the caption
says adds up to 50 uT to a real reading, is left out). It peaks at 781.2 uT at x = 0 and falls to half (the dashed line,
390.6 uT) at x = -26.91 and 26.91 mm (dots, by bisection; asserted to 0.05 mm, the caption prints 781 and 26.9); the
arrow from 0 to the right half point is labelled 26.9 mm. The middle of the two half points (accent), at x = 0, marks
the sensor. Checked, not printed: at h = 3 cm the peak is 1851.9 uT with the half points at 20.18 mm, at h = 5 cm 400.0
uT and 33.64 mm; the field on the axis 3 cm + 4 mm from the magnet is 1272 uT, the "about 1300 uT" of the text.
"""

import math

import numpy as np


from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

MU0_4PI = 1e-7                                  # T m / A
M_FIND = 0.25                                   # A m^2, the magnet that finds the sensor
H_FIND = 0.04                                   # m, from the magnet to the sensor


def bsize(x, h=H_FIND):
    """The size of the field (tesla) of the dipole at the offset x (m) along the phone, h from the sensor."""
    r = np.hypot(x, h)
    c = h / r
    return MU0_4PI * M_FIND * np.sqrt(1 + 3 * c * c) / r ** 3


def bisect(f, a, b, xtol=1e-12):
    """A root of f between a and b, where f changes sign, by bisection."""
    fa = f(a)
    while b - a > xtol:
        m = 0.5 * (a + b)
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return 0.5 * (a + b)


def half_point(h):
    peak = float(bsize(0.0, h))
    return peak, bisect(lambda x: bsize(x, h) - peak / 2, 0.0, 0.2, xtol=1e-12)


PEAK, XH = half_point(H_FIND)
assert abs(PEAK * 1e6 - 781.2) < 0.05 and round(PEAK * 1e6) == 781
assert abs(XH * 1e3 - 26.91) < 0.05 and round(XH * 1e3, 1) == 26.9
XL = -bisect(lambda x: bsize(x) - PEAK / 2, -0.2, 0.0, xtol=1e-12)
assert abs(XL - XH) < 1e-9 and abs((XL - XH) / 2) < 1e-9       # the half points sit symmetric: the middle is x = 0
for h, pk, xh in ((0.03, 1851.9, 20.18), (0.05, 400.0, 33.64)):
    p, x = half_point(h)
    assert abs(p * 1e6 - pk) < 0.05 and abs(x * 1e3 - xh) < 0.005

# the box, in centimetres
HS = 5.0                                        # half the side
P0 = np.array([1.5, 0.5, -1.0])                 # the centre of the magnet
TILT = math.radians(30.0)
AXIS = np.array([math.sin(TILT), 0.0, math.cos(TILT)])
E1 = np.array([math.cos(TILT), 0.0, -math.sin(TILT)])
E2 = np.array([0.0, 1.0, 0.0])
R_MAG, T_MAG = 0.5, 0.3                         # the disc: radius and thickness
R_CORK = 0.6
CELLS = np.array([-4.0, -2.0, 0.0, 2.0, 4.0])
SENSOR = (0.0, -2.0)                            # the sensor on the top face
PHONE = (-3.5, 3.5, -3.2, 10.8)                 # x0, x1, y0, y1 of the phone on the top face
assert abs(np.dot(AXIS, E1)) < 1e-15 and abs(math.degrees(math.acos(AXIS[2])) - 30.0) < 1e-12
assert all(HS - abs(P0[k]) - R_MAG >= 3.0 for k in range(3))   # the magnet keeps more than 3 cm from each face
assert PHONE[0] < SENSOR[0] < PHONE[1] and PHONE[2] < SENSOR[1] < PHONE[3]
K, ANG = 0.42, math.radians(35.0)


def ob(x, y, z):
    return np.array([x + K * y * math.cos(ANG), z + K * y * math.sin(ANG)])


def obs(pts):
    return [ob(*p) for p in pts]


ALT = ("Two panels. (a) A closed cardboard cube, drawn in an oblique view. Its top, front and right faces each carry "
       "a grid of 5 by 5 dots, the centres of cells of 2 centimetres; the left edge of the front face is marked 10 "
       "centimetres and the gap between two neighbouring dots 2 centimetres. Inside, drawn dashed as through the "
       "cardboard, a cork stands on the bottom, a little off the centre, and on it a disc magnet tilted 30 degrees "
       "from the vertical toward the right, its north face marked N. A phone lies flat on the top face, screen up, "
       "longer than the box so that its far end sticks out at the back, with the mark of its sensor in the accent "
       "colour on a grid point near the front. The axes x, y and z stand beside the box. (b) A graph of the size of "
       "the field of a magnet held 4 centimetres from the sensor, in the model of a point dipole, against its offset "
       "along the phone, from minus 60 to 60 millimetres. The solid curve is a peak of 781 microtesla at zero; a "
       "dashed line at half that height meets it at minus 26.9 and 26.9 millimetres, marked by dots, and an arrow "
       "marks the 26.9 millimetres from the middle to one of them. The middle of the two dots, at zero, is marked in "
       "the accent colour as the sensor.")


def rounded(x0, x1, y0, y1, r, n=7):
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for t in np.radians(np.linspace(a0, a0 + 90, n)):
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


def face_grid(c, fix, val, phone=None):
    """The 25 centres of the cells of one face, but those under the phone: the coordinate `fix` has the value val."""
    other = [k for k in range(3) if k != fix]

    def p3(u, v):
        p = [0.0, 0.0, 0.0]
        p[fix], p[other[0]], p[other[1]] = val, u, v
        return p

    for u in CELLS:
        for v in CELLS:
            if phone and phone[0] - 0.3 < u < phone[1] + 0.3 and phone[2] - 0.3 < v < phone[3] + 0.3:
                continue
            c.point(ob(*p3(u, v)), r=0.9, color="ink")


def disc(center, n=73):
    t = np.linspace(0, 2 * math.pi, n)
    return [center + R_MAG * (math.cos(s) * E1 + math.sin(s) * E2) for s in t]


@figure("f3-08-lab-setup", size=(FULL, 2.55), panels=2, ratios=(1.0, 1.05), share=False, alt=ALT)
def lab_setup(a, b):
    corners = {(i, j, k): ob(i * HS, j * HS, k * HS) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)}
    hidden = (-1, 1, -1)
    a.polygon([corners[q] for q in ((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))], fill=tint("muted", 0.95),
              color=None, layer=0)
    a.polygon([corners[q] for q in ((1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1))], fill=tint("muted", 0.88),
              color=None, layer=0)
    face_grid(a, 1, -HS)
    face_grid(a, 0, HS)
    face_grid(a, 2, HS, PHONE)
    # inside, as seen through the cardboard: the cork and the magnet
    zc = P0[2] - R_MAG * math.sin(TILT) - 0.5 * T_MAG * math.cos(TILT)
    ring = [(P0[0] + R_CORK * math.cos(s), P0[1] + R_CORK * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 73)]
    for z in (-HS, zc):
        a.path([ob(x, y, z) for x, y in ring], color="muted", width=style.CONSTR, dash="dashed")
    sil = np.array([ob(x, y, 0.0) for x, y in ring])
    for k in (int(np.argmin(sil[:, 0])), int(np.argmax(sil[:, 0]))):
        a.path([ob(*ring[k], -HS), ob(*ring[k], zc)], color="muted", width=style.CONSTR, dash="dashed")
    south, north = disc(P0 - 0.5 * T_MAG * AXIS), disc(P0 + 0.5 * T_MAG * AXIS)
    a.polygon(obs(north), fill=tint("ink", 0.55), color="ink", width=style.CONSTR, dash="dashed")
    a.path(obs(south), color="ink", width=style.CONSTR, dash="dashed")
    for s in (0, 36):
        a.path([ob(*south[s]), ob(*north[s])], color="ink", width=style.CONSTR, dash="dashed")
    up = P0 + 0.5 * T_MAG * AXIS
    a.path([ob(*up), ob(*(up + 2.4 * AXIS))], color="ink", width=style.CONSTR)
    a.path([ob(*up), ob(*(up + np.array([0, 0, 2.4])))], color="muted", width=style.CONSTR, dash="dashed")
    a.angle(ob(*up), ob(*(up + AXIS)), ob(*(up + np.array([0, 0, 1.0]))), r=14)
    a.label(ob(*(up + 1.9 * np.array([0.18, 0, 0.98]))), "30^\\circ", pos="above", gap=1, size="footnotesize")
    a.label(ob(*(P0 + (0.5 * T_MAG + 0.1) * AXIS + R_MAG * E1)), "\\mathrm{N}", pos="right", gap=2.5)
    # the edges of the box
    for p in corners:
        for q in corners:
            if p < q and sum(x != y for x, y in zip(p, q)) == 1:
                if hidden in (p, q):
                    a.path([corners[p], corners[q]], color="muted", width=style.CONSTR, dash="dashed")
                else:
                    a.path([corners[p], corners[q]], color="ink", width=style.VECTOR)
    # the phone on the top face, screen up, and the mark of its sensor
    x0, x1, y0, y1 = PHONE
    a.polygon([ob(x, y, HS) for x, y in rounded(x0, x1, y0, y1, 0.9)], fill="white", color="ink",
              width=style.VECTOR)
    a.polygon([ob(x, y, HS) for x, y in rounded(x0 + 0.45, x1 - 0.45, y0 + 1.3, y1 - 1.3, 0.3)],
              fill=tint("muted", 0.85), color="muted", width=style.CONSTR)
    a.point(ob(SENSOR[0], SENSOR[1], HS), r=2.0, color="accent")
    # sizes and axes
    ph.dimension(a, ob(-HS, -HS, -HS) + (-0.9, 0), ob(-HS, -HS, HS) + (-0.9, 0))
    a.text(ob(-HS, -HS, 0) + (-1.0, 0), "10 cm", pos="left", gap=2)
    ph.dimension(a, ob(-4.0, -HS, -HS) + (0, -0.7), ob(-2.0, -HS, -HS) + (0, -0.7))
    a.text(ob(-3.0, -HS, -HS) + (0, -0.8), "2 cm", pos="below", gap=2)
    o = ob(HS, -HS, -HS) + (3.7, -1.4)
    a.arrow(o, o + (1.6, 0), color="muted", width=style.AXIS, label="x", pos="right")
    a.arrow(o, o + ob(0, 3.6, 0), color="muted", width=style.AXIS, label="y", pos="above right")
    a.arrow(o, o + (0, 1.6), color="muted", width=style.AXIS, label="z", pos="above")
    a.caption = "the box, the magnet and the phone"

    f = ph.Frame(b, (-60, 60), (0, 900), box=(0, 0, 4.6, 3.1))
    f.axes("", "", xticks=[-60, -30, 0, 30, 60], yticks=[0, 300, 600, 900], grid=False, over=0.2)
    b.label(f(-60, 900) + (0, 0.2), "|\\mathbf{B}|\\;(\\mu\\mathrm{T})", pos="right", gap=4)
    b.text(f(0, 0) + (0, -0.62), "offset along the phone (mm)", pos="center")
    xs = np.linspace(-0.06, 0.06, 601)
    f.curve((xs * 1e3, bsize(xs) * 1e6), color="ink", width=style.CURVE)
    hy = PEAK / 2 * 1e6
    b.path([f(-60, hy), f(60, hy)], color="muted", width=style.CTRL, dash="dashed")
    for x in (-XH, XH):
        f.point(x * 1e3, hy, r=1.9)
    b.path([f(0, 290), f(XH * 1e3, 290)], color="ink", width=style.CTRL, arrow="<->")
    b.label(f(XH * 1e3 / 2, 290), "26.9\\ \\mathrm{mm}", pos="below", gap=2, size="footnotesize")

    b.label(f(0, PEAK * 1e6), "781\\ \\mu\\mathrm{T}", pos="above right", gap=3, size="footnotesize")
    f.point(0, hy, r=2.2, color="accent")
    b.text(f(0, hy), "sensor", pos="above", color="accent", gap=4)
    b.caption = "finding the sensor (point dipole)"
