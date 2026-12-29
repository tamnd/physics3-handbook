"""E3, Chapter 13, fig:lim-lab-setup (sec:lim-prism-lab). The water prism lab seen from above, not to scale.

Units of the drawing are millimetres, but the tube is drawn 170 long for its 333 mm and the ruler 180 from the lens
for its 15 cm; the prism has the side PS = 70 (75 mm). The page x is the axis of the tube, the light goes along +x,
and the prism bends it towards +y.

From the left: the lamp (a circle) and an arrow into the slit at the far end of the tube; the tube, 44 across; the
light from the slit spreads over the lens (a pale fan); the lens at x = 0 and the card with its hole 12 mm across
(HOLE = 6 each side) on the lens end, labelled "card, hole 12 mm"; the dimension 333 mm from the slit to the lens,
below the label of the lens.
The beam leaves the hole along the axis (the accent).

The prism: an equilateral triangle (A = 60 deg) on a thin book (a pale rectangle), its base on the side of +y, turned so
that the beam meets it at minimum deviation for the green line: it enters the middle E of the left face, runs
parallel to the base to the middle X of the right face, and leaves at DM = delta_m(546.07 nm) = 23.71 deg to the
axis. Without the prism the beam goes straight on (dashed) to position 1 on the ruler, R0 = (180, 0). The ruler
lies square to the line U at 12 deg off the axis, towards +y; position 2 is where the bent beam meets it (asserted
on the ruler). At each position the phone is a slab 8 thick and 30 long, its front face through the camera (a dot),
square to U; position 1 is drawn with a dashed edge (the phone before and after the prism), position 2 solid. The
angle delta_m is marked at the point Q where the bent beam, drawn back, meets the axis (an arc of radius 85, which
clears the prism and the phones, asserted); the 12 deg between the axis and the line of sight of the phone at
position 1 is marked at R0 below the axis.

The numbers of the design (asserted, the index of water at 20 C relative to air from _e3_13d.daimon, the vacuum
wavelength 1.000277 times that in air, divided by 1.00027): delta_m = 23.71 deg at 546.07 nm and 24.35 deg at 404.66
nm (A = 60 deg); from 435.83 to 579.07 nm delta_m changes by 0.532 deg, 28 pixels at f = 3014 px; the slit, 0.1 mm at
333 mm, is 0.9 px wide; the yellow lines of 576.96 and 579.07 nm lie 0.3 px apart, and reading them at their mean is
off by less than 0.003 deg; the prism of side 75 mm, 20 mm deep, holds 49 mL; dn/d(delta_m) = 0.0130 per degree,
dn/dA = -0.0072 per degree; a prism turned 1 deg from minimum deviation raises delta_m by 0.009 deg, 1.2e-4 in n, and
at the setting for the green line the other lines are within 0.001 deg of their minimum.
"""

import math

import numpy as np

from _e3_13 import W
from _e3_13d import N_AIR, VAC, daimon
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

D2R = math.pi / 180


def n_w(nm):
    return float(daimon(nm * VAC / 1000)) / N_AIR


def dmin(n, a=60.0):
    return 2 * math.asin(n * math.sin(a * D2R / 2)) / D2R - a


def dev(n, a, i):
    r1 = math.asin(math.sin(i * D2R) / n)
    return i + math.asin(n * math.sin(a * D2R - r1)) / D2R - a


def n_from(d, a):
    return math.sin((a + d) * D2R / 2) / math.sin(a * D2R / 2)


F_DESIGN = 3014.0
DM = dmin(n_w(546.075))
assert round(DM, 2) == 23.71 and round(dmin(n_w(404.6565)), 2) == 24.35
_spread = dmin(n_w(435.8335)) - dmin(n_w(579.067))
assert round(_spread, 3) == 0.532 and round(_spread * D2R * F_DESIGN) == 28
assert round(0.1 / 333 * F_DESIGN, 1) == 0.9
_dy = dmin(n_w(576.961)) - dmin(n_w(579.067))
assert round(_dy * D2R * F_DESIGN, 1) == 0.3 and _dy / 2 < 0.003
assert round(math.sqrt(3) / 4 * 75 ** 2 * 20 / 1000) == 49
_h = 1e-4
assert round((n_from(DM + _h, 60) - n_from(DM - _h, 60)) / (2 * _h), 4) == 0.0130
assert round((n_from(DM, 60 + _h) - n_from(DM, 60 - _h)) / (2 * _h), 4) == -0.0072
_imin = math.asin(n_w(546.075) * math.sin(30 * D2R)) / D2R
assert round(dev(n_w(546.075), 60, _imin + 1) - DM, 3) == 0.009
assert round((dev(n_w(546.075), 60, _imin + 1) - DM) * 0.0130, 5) == 0.00012
assert all(dev(n_w(x), 60, _imin) - dmin(n_w(x)) < 0.001 for x in (404.6565, 435.8335, 579.067))

# ---------------------------------------------------------------- the drawing (units: mm, not to scale)
XS, RT, HL, HOLE = -170.0, 22.0, 20.0, 6.0      # the slit, the half widths of the tube and the lens, the hole
PS, XE, XR = 70.0, 52.0, 180.0                   # the side of the prism, its entry point, the ruler on the axis
TILT = 12.0                                      # the line of the phone from the axis
LIGHT = "#FFF3C4"


def unit(deg):
    return np.array([math.cos(deg * D2R), math.sin(deg * D2R)])


BASE = unit(DM / 2)                              # along the base, and the beam inside the water
NORM = unit(DM / 2 + 90)                         # out of the base
E = np.array([XE, 0.0])
G = E + PS / 4 * BASE + PS * math.sqrt(3) / 12 * NORM
B1 = G - PS / 2 * BASE + PS * math.sqrt(3) / 6 * NORM
B2 = G + PS / 2 * BASE + PS * math.sqrt(3) / 6 * NORM
C = G - PS * math.sqrt(3) / 3 * NORM
X = (B2 + C) / 2
assert np.allclose(E, (B1 + C) / 2) and abs(np.linalg.norm(B2 - B1) - PS) < 1e-9
assert abs(np.linalg.norm(C - B1) - PS) < 1e-9 and abs(np.linalg.norm(C - B2) - PS) < 1e-9
# minimum deviation: the angles of incidence and of leaving are equal, and they give DM with n of 546 nm
_nf = unit(math.degrees(math.atan2(*(C - B1)[::-1])) + 90)    # the normal of the left face, outward or inward
_inc = math.degrees(math.acos(abs(_nf @ np.array([1.0, 0.0]))))
assert abs(math.sin(_inc * D2R) - n_w(546.075) * math.sin(30 * D2R)) < 1e-9
OUT = unit(DM)
U = unit(TILT)                                   # the line of sight, from the phone back towards the prism is -U
RUL = unit(TILT + 90)                            # along the ruler
R0 = np.array([XR, 0.0])
P1 = R0
P2 = X + ((R0 - X) @ U) / (OUT @ U) * OUT
assert abs((P2 - R0) @ U) < 1e-9
SEP = float((P2 - P1) @ RUL)
Q = np.array([X[0] - X[1] / math.tan(DM * D2R), 0.0])     # the bent beam drawn back meets the axis
R_ARC = 85.0
assert max(np.linalg.norm(p - Q) for p in (B1, B2, C)) < R_ARC - 15
assert np.linalg.norm(P1 - Q) > R_ARC + 12 and np.linalg.norm(P2 - Q) > R_ARC + 12
PH_L, PH_T = 30.0, 8.0
assert SEP > PH_L + 4                            # the two phones do not overlap
BOOKS = (B1[0] - 6, C[1] - 16, B2[0] + 12, B1[1] + 12)
assert BOOKS[2] < XR - 30 and BOOKS[0] > 20          # clear of the label of the lens


def phone(p):
    return [p - PH_L / 2 * RUL, p + PH_L / 2 * RUL, p + PH_L / 2 * RUL + PH_T * U, p - PH_L / 2 * RUL + PH_T * U]


ALT = ("A view from above of the water prism lab, not to scale. At the left a lamp shines into a slit at the far end "
       "of a tube; the light spreads in a pale fan to a lens at the near end, 333 millimetres from the slit, and a "
       "card with a hole 12 millimetres across closes that end. A thin parallel beam leaves the hole along the axis. "
       "It enters a triangular prism of water standing on a thin book, crosses it parallel to the base and leaves bent "
       "towards the base. A dashed line shows the straight path the beam takes without the prism. Further on, a ruler "
       "lies across both paths, square to a line 12 degrees off the axis of the tube. A phone stands against it at "
       "position 1, where the straight beam enters its camera, and again at position 2, where the bent beam does. An "
       "arc marks the deviation delta m between the two beams, about 24 degrees, and a small arc at position 1 marks "
       "the 12 degrees between the axis and the line of sight of the phone.")


@figure("e3-13-lab-setup", size=(W(1.0), 2.4), alt=ALT)
def lab_setup(c):
    # the lamp, the slit and the tube
    c.circle((XS - 34, 0.0), 8.0, fill="light", color="ink", width=style.CTRL)
    c.arrow((XS - 24, 0.0), (XS - 2, 0.0), color="ink", width=style.CTRL)
    c.polygon([(XS, 0.0), (0.0, HL - 0.5), (0.0, -HL + 0.5)], fill=LIGHT, color=None, layer=FILL)
    for s in (1, -1):
        c.segment((XS, s * RT), (0.0, s * RT), color="ink", width=style.CURVE)
        c.segment((XS, s * RT), (XS, s * 1.2), color="ink", width=style.CURVE)
    # the lens and the card with its hole
    lens = [(0.0 + 2.6 * (1 - (y / HL) ** 2) * s, y) for s in (1, -1) for y in np.linspace(-HL, HL, 25) * s]
    c.polygon(lens, fill="accent!15", color="ink", width=style.CONSTR)
    for s in (1, -1):
        c.polygon([(3.2, s * HOLE), (5.2, s * HOLE), (5.2, s * (RT + 4)), (3.2, s * (RT + 4))], fill="ink",
                  color=None)
    # the thin book and the prism
    c.polygon([(BOOKS[0], BOOKS[1]), (BOOKS[2], BOOKS[1]), (BOOKS[2], BOOKS[3]), (BOOKS[0], BOOKS[3])],
              fill="muted!15", color="muted", width=style.CONSTR, layer=FILL)
    c.polygon([B1, B2, C], fill="accent!12", color="ink", width=style.CTRL)
    # the beams: without the prism (dashed) and through it
    c.segment((5.2, 0.0), P1 - 2 * U, color="accent", width=style.CTRL, dash="dashed")
    c.path([(5.2, 0.0), E, X], color="accent", width=style.CURVE)
    c.arrow(X, P2 - 2 * U, color="accent", width=style.CURVE)
    # the ruler and the phone at its two positions
    r0, r1 = P1 - 30 * RUL + (PH_T + 1) * U, P2 + 34 * RUL + (PH_T + 1) * U
    c.polygon([r0, r1, r1 + 7 * U, r0 + 7 * U], fill="light", color="ink", width=style.CONSTR)
    for k in range(0, 61, 10):
        p = r0 + (k + 2) * (r1 - r0) / np.linalg.norm(r1 - r0)
        c.segment(p + 7 * U, p + 4.5 * U, color="ink", width=style.CONSTR)
    c.polygon(phone(P1), fill="white", color="ink", width=style.CTRL, dash="dashed")
    c.polygon(phone(P2), fill="white", color="ink", width=style.CTRL)
    for p in (P1, P2):
        c.circle(p + 1.6 * U, 1.4, fill="ink", color="ink", width=style.CONSTR)
    # the angles
    c.arc(Q, R_ARC, 0.0, DM, color="ink", width=style.CTRL)
    c.label(Q + (R_ARC + 2) * unit(DM / 2), r"\delta_\mathrm{m}", pos="left", gap=2)
    c.segment(P1, P1 - 75 * U, color="muted", width=style.CONSTR, dash="dashed")
    c.arc(P1, 60.0, 180.0, 180.0 + TILT, color="ink", width=style.CTRL)
    c.label(P1 + 62 * unit(180 + TILT / 2), r"12^\circ", pos="left", gap=1)
    # the dimension of the tube and the labels
    ph.dimension(c, (XS, -RT), (0.0, -RT), r"333\ \mathrm{mm}", offset=-20, ext=False)
    c.text((XS - 34, 0.0), "lamp", pos="below", gap=10)
    c.text((XS, RT), "slit", pos="above", gap=2)
    c.text((XS + 6, RT), "tube", pos="below right", gap=3)
    c.text((0.0, -RT), "lens", pos="below left", gap=2)
    c.text((5.2, RT + 4), "card, hole 12 mm", pos="above left", gap=2)
    c.text(G, "prism", pos="center")
    c.text((BOOKS[0], BOOKS[1]), "thin book", pos="above right", gap=2)
    c.text(r1 + 7 * U, "ruler", pos="above", gap=2)
    c.text(P1 + (PH_T + 9) * U, "position 1", pos="right", gap=3)
    c.text(P2 + (PH_T + 9) * U, "position 2", pos="right", gap=3)
