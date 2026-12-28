"""E3, Chapter 9, fig:fpi-rings. The rings of an etalon.

(a) The set-up, a sketch not to scale: a broad lamp, the etalon (two glass plates with their coated faces inward, a
gap d apart), a lens and a screen in its focal plane, a focal length f behind it. One ray from the lamp at the angle
theta (drawn at 12 degrees) bounces to and fro in the gap; the beams that leave are parallel, and the lens brings
them to one point at the height f tan(theta), close to f theta, on the screen. The bending in the thin plates is left
out. Short grey arrows at the lamp show that it sends light at many angles.

(b) The rings computed from the Airy function for one line at 589.0 nm, R = 0.90 (F = 360, finesse 29.8), f = 200 mm,
air in the gap, with the exact cosine: T(theta) = 1 / (1 + F sin^2(pi m0 cos(theta))) at the radius r = f theta
(the text's r = f theta). With d = 5.00 mm exactly the order at the centre is m0 = 2 d / lambda = 16977.93, with the
excess 0.93. The caption asks for q = 0.30, so the gap is taken as d = 4.99981 mm, which is m0 = 16977.30: a change
of 0.19 um, invisible at three figures, that moves the excess to 0.30 (asserted). The first rings then have the
radii 1.1890, 2.4751, 3.2921 and 3.9434 mm, within 1e-4 mm of the paraxial values r^2 = (p - 1 + q) f^2 lambda / d
of eq:fpi-rings, which round to 1.19, 2.47 and 3.29 mm with the step 4.71 mm^2 (asserted; the paraxial r2 is
2.47499, so the exact 2.4751 sits on the edge of the rounding). The field of view is r <= 4.2 mm, so four rings show. The disc is
painted from the outside in, in grey levels of T (the grey of _e3_07, gamma encoded), with fine steps of the order
near each ring and coarse ones between (rings of equal grey are merged).
"""

import math

import numpy as np

from _e3_07 import hexcol, _encode
from _e3_09b import W, airy, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM = 589.0e-6              # mm
F_LENS = 200.0              # mm
RR = 0.90
M1, Q = 16977, 0.30
M0 = M1 + Q
D = M0 * LAM / 2            # mm
RMAX = 4.2                  # mm
assert abs(D - 5.00) < 2e-4 and round(2 * 5.00 / LAM, 2) == 16977.93
STEP = F_LENS ** 2 * LAM / 5.00
assert round(STEP, 2) == 4.71


def ring_r(p):
    """The radius (mm) of the p-th bright ring, exact cosine."""
    return F_LENS * math.acos((M1 - (p - 1)) / M0)


RADII = [ring_r(p) for p in (1, 2, 3, 4)]
PARAX = [math.sqrt(STEP * (p - 1 + Q)) for p in (1, 2, 3)]
assert [round(r, 2) for r in PARAX] == [1.19, 2.47, 3.29]
assert all(abs(r - t) < 1e-4 for r, t in zip(RADII, PARAX))
assert RADII[3] < RMAX < ring_r(5)


def T(r):
    th = np.asarray(r, float) / F_LENS
    return airy(2 * math.pi * M0 * np.cos(th), RR)


assert abs(float(T(RADII[0])) - 1) < 1e-9 and float(T(0.0)) < 0.005
assert round(4 * RR / (1 - RR) ** 2) == 360 and round(math.pi * math.sqrt(RR) / (1 - RR), 1) == 29.8

# ---------------------------------------------------------------------------------------------- (a) the set-up
XL0, XL1 = -3.0, -2.82      # the lamp
XA, XB = -1.85, -1.35       # the coated faces of the etalon
TPL = 0.1                   # the thickness of a plate
XLENS, FD = 0.0, 2.2        # the lens and the drawn focal length
HH = 0.95                   # half the height of the parts
TH = math.radians(12.0)
Y0 = -0.65                  # where the ray meets the first coated face
R_ARC = 1.0                 # the arc of theta at the lens; its label sits below the axis, clear of the rays

ALT = ("Two panels. (a) A sketch of the set-up, from the side: a broad lamp on the left sends light at many angles "
       "through an etalon, two glass plates a gap d apart. One ray at the angle theta bounces to and fro in the gap, "
       "and three parallel beams leave it. A lens brings them to one point on a screen one focal length f behind "
       "the lens, at the height f theta above the axis. (b) The rings on the screen, computed for light of 589.0 "
       "nanometres, d = 5.00 millimetres, R = 0.90 and f = 200 millimetres: thin bright rings on a dark ground, of "
       "radii about 1.19, 2.47, 3.29 and 3.94 millimetres, closer together farther out. The centre is dark. A "
       "scale below runs from minus 4 to 4 millimetres.")


def rings(c):
    phi_max = M0 * (1 - math.cos(RMAX / F_LENS))
    phis = [0.0]
    while phis[-1] < phi_max:
        x = phis[-1]
        k = round(x - Q)
        phis.append(x + (0.003 if abs(x - (Q + k)) < 0.12 else 0.04))
    phis[-1] = phi_max
    rs = [F_LENS * math.acos(1 - p / M0) for p in phis]
    bands = []                                   # (outer radius, colour), from the centre out
    for r0, r1 in zip(rs[:-1], rs[1:]):
        col = hexcol((_encode(float(T(0.5 * (r0 + r1)))),) * 3)
        if bands and bands[-1][1] == col:
            bands[-1] = (r1, col)
        else:
            bands.append((r1, col))
    for r, col in reversed(bands):
        c.circle((0, 0), r, color=None, fill=col)
    c.circle((0, 0), RMAX, color="ink", width=style.CONSTR)
    y = -RMAX - 0.6
    c.segment((-4.0, y), (4.0, y), color="ink", width=style.AXIS)
    for t in (-4, -2, 0, 2, 4):
        c.tick((t, y), (0, 1))
        c.label((t, y), f"{t}", pos="below", gap=2.6, tick=True)
    c.label((4.0, y), r"x\;(\mathrm{mm})", pos="right", gap=4)
    return len(bands)


@figure("e3-09-rings", size=(W(1.0), 2.3), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def rings_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the set-up
    a.path([(XL0, -HH), (XL1, -HH), (XL1, HH), (XL0, HH)], color="ink", width=style.CTRL, fill="accent!30",
           closed=True)
    for y, ang in ((0.55, 25.0), (0.55, -5.0), (0.05, 15.0), (-0.45, -20.0), (-0.45, 8.0)):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        a.arrow((XL1 + 0.02, y), np.array([XL1 + 0.02, y]) + 0.42 * u, color="muted", width=style.CTRL)
    a.text((0.5 * (XL0 + XL1), HH), "broad lamp", pos="above", gap=3)
    for x0, x1, face in ((XA - TPL, XA, XA), (XB, XB + TPL, XB)):
        a.region([(x0, -HH), (x1, -HH), (x1, HH), (x0, HH)], color="muted", k=0.75, edge="ink", width=style.CTRL)
        a.segment((face, -HH), (face, HH), color="ink", width=1.6)
    a.text((0.5 * (XA + XB), -HH), "etalon", pos="below", gap=3)
    ph.dimension(a, (XA, HH + 0.12), (XB, HH + 0.12), "d", ext=False)
    ys = np.linspace(-HH, HH, 41)
    lens = ([(XLENS + 0.1 * (1 - (y / HH) ** 2) + 0.015, y) for y in ys]
            + [(XLENS - 0.1 * (1 - (y / HH) ** 2) - 0.015, y) for y in ys[::-1]])
    a.region(lens, color="muted", k=0.75, edge="ink", width=style.CTRL)
    a.text((XLENS, -HH), "lens", pos="below", gap=3)
    xs = XLENS + FD
    a.segment((xs, -HH), (xs, HH), color="ink", width=1.4)
    a.text((xs, -HH), "screen", pos="below", gap=3)
    a.segment((XL1, 0.0), (xs + 0.15, 0.0), color="muted", width=style.CTRL, dash="dash dot")
    ph.dimension(a, (xs, -HH - 0.42), (XLENS, -HH - 0.42), "f", ext=False)
    # the ray: from the lamp to the gap, to and fro, three beams out, through the lens to one point
    t = math.tan(TH)
    g = XB - XA
    ray(a, (XL1, Y0 - (XA - XL1) * t), (XA, Y0), width=style.VECTOR, at=0.5)
    zig = [(XA, Y0)]
    for k in range(5):
        zig.append((XB if k % 2 == 0 else XA, Y0 + (k + 1) * g * t))
    a.path(zig, color="accent", width=style.CTRL)
    focus = np.array([xs, FD * t])
    for k in range(3):
        ye = Y0 + (2 * k + 1) * g * t
        yl = ye + (XLENS - XB) * t
        ray(a, (XB, ye), (XLENS, yl), width=style.VECTOR, at=0.55)
        a.segment((XLENS, yl), focus, color="accent", width=style.VECTOR)
    a.segment((XLENS, 0.0), focus, color="muted", width=style.CONSTR, dash="dashed")
    a.arc((XLENS, 0.0), R_ARC, 0.0, math.degrees(TH), color="ink", width=style.CTRL)
    a.label((XLENS + R_ARC, 0.0), r"\theta", pos="below", gap=2)
    a.point(focus, color="accent", r=1.8)
    ph.dimension(a, (xs + 0.15, focus[1]), (xs + 0.15, 0.0), r"f\theta", ext=False)
    a.caption = "the set-up"
    # ------------------------------------------------------------------------------------- (b) the rings
    rings(b)
    b.caption = r"rings at $589.0\ \mathrm{nm}$"
