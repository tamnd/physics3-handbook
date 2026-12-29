"""E3, Chapter 12, fig:grt-lab-setup (lab lab:grt-dvd-spectrometer). The DVD spectrometer seen from above.

To scale except the slit, in millimetres; the page x is the axis z of the tubes (the light goes along +z) and the page
y is the axis x along the DVD. A section through the axis: the walls of the tubes show as lines.

The near end, from the inside out: the lens of reading glasses (+3 dioptres, f_c = 333 mm), drawn 3 mm thick at its
middle and 1.56 mm at its rim (asserted), its faces arcs of radius 333 mm (a biconvex lens with n = 1.5), 43.8 mm
across, from z = -4.1 to -1.1; the mask, black card 0.5 mm thick with a hole 25 mm across, from z = -1.1 to -0.6; the
piece of DVD, 40 mm across and drawn 0.6 mm thick, outside the mask, its face at z = 0. The outer tube, rolled from
the long side of an A4 sheet, is 297 mm long and 44 mm across, from z = -298.1 to the mask at -1.1. The inner tube,
297 mm long and 40 mm across, slides in it; the slit closes its far end, 333 mm behind the middle of the lens (z =
-335.6, asserted), so its open end lies at z = -38.6, inside the outer tube. The slit is two edges with a gap drawn 3
mm wide (the true 0.1 mm would not show), labelled "slit, 0.1 mm"; a short arrow brings the light in, and the light
from the slit spreads over the lens (a pale fan).

The phone: the camera axis is turned by 50 degrees from the axis of the tubes and aimed at the middle of the hole (the
point z = 0, x = 0 of the face of the DVD); the lens L sits 12 mm from there along it (the text: 1 to 1.5 cm), at z =
7.71, x = 9.19 (asserted). The phone is a slab 8 mm thick, its front face through L square to the camera axis; it
reaches 10.07 mm from L towards the tube, where its edge rests on the end of the outer tube at z = 0, x = 15.66, on
the side to which the colours go (on the DVD over the mask, between the hole at 12.5 and the rim at 22, asserted), and
70 mm the other way; it crosses neither the DVD nor the tube (asserted).

The first order of the DVD, d = 740 nm lit square on: sin theta = lambda/d, so 400 nm leaves at 32.7 degrees and 700
nm at 71.1 degrees (asserted). The ray of the wavelength lambda that reaches the middle of the lens leaves the DVD at
x = 9.19 - 7.71 tan(theta), from 4.24 mm at 400 nm to -13.31 mm at 700 nm (asserted). For 400 to 650 nm it lies inside
the hole (|x| < 12.5); for 700 nm it lies 0.8 mm behind the mask, so the ray of 700 nm is drawn at 71.1 degrees from
the edge of the hole, x = -12.5, and meets the pupil 0.28 mm from its middle (asserted; the pupil is 2.36 mm across),
so 700 nm still reaches the camera. The rays of 400, 450, ..., 700 nm are drawn in their colours (mix_hex). The field
of the camera, +-33.8 degrees about its axis, takes in the directions from 16.2 to 83.8 degrees from the axis of the
tubes (asserted to hold all the rays and the D lines at 52.8 degrees); it is shaded faintly (accent!12, a polygon
drawn above the white of the inset) between L and the face of the DVD, for |x| up to 20 mm.

The inset, below, shows the near end four times larger: the part z from -6 to 28 mm, x from -28.5 to 23.5 mm, marked
by a dashed box in the main drawing and joined to it by two thin lines. Shapes are cut to that part (clip_poly,
clip_seg). In the inset the camera axis is dashed in front of the lens (the lens a dot), and a dashed line parallel to
the axis of the tubes and the camera axis run from the lens through the phone and out behind it, where an arc of
radius 14.5 mm (behind the back of the phone, asserted) marks the 50 degrees between them. The labels 400 nm and 700
nm stand at the left of the inset, at the heights where those rays leave the DVD; DVD, mask and lens stand at the
lower right of the near end, in front of the DVD, the last two with short leaders; phone stands in the white below the
slab, at z = 19, x = -11 mm (the face of the phone is at x = -0.3 there, asserted).
"""

import math

import numpy as np

from _e3_12b import W, clip_poly, clip_seg, inset, mix_hex
from phb.figlib import figure, style

D = 740.0                                    # the track spacing of the DVD (nm)
FC, LT = 333.0, 297.0                        # the focal length of the lens, the length of a tube (mm)
TD, RD = 0.6, 20.0                           # the thickness and the half width of the DVD
TM, RH = 0.5, 12.5                           # the thickness of the mask and the radius of its hole
ZE = -TD - TM                                # the end of the outer tube, closed by the mask
RO, RI = 22.0, 20.0                          # the half widths of the outer and the inner tube
LC, RL, HL = 1.5, 333.0, 21.9                # the half thickness, the radius of the faces, the half width of the lens
ZL = ZE - LC                                 # the middle plane of the lens
ZS = ZL - FC                                 # the slit
CAM, DIST = 50.0, 12.0                       # the camera axis from the tube axis (degrees), the lens from the DVD
HALF = 33.8                                  # the half field of the camera
PUPIL = 4.25 / 1.8                           # the diameter of the pupil (mm)
U = np.array([math.cos(math.radians(CAM)), math.sin(math.radians(CAM))])     # away from the DVD
V = np.array([-math.sin(math.radians(CAM)), math.cos(math.radians(CAM))])    # along the face, towards +x
LENS = DIST * U                              # (z, x) of the lens of the phone
EDGE = LENS[0] / math.sin(math.radians(CAM))  # from the lens to the edge of the phone that rests on the end
PHONE = [LENS + EDGE * V, LENS - 70 * V, LENS - 70 * V + 8 * U, LENS + EDGE * V + 8 * U]
SLIT = 1.5                                   # the half gap of the slit as drawn
LAMS = list(range(400, 701, 50))


def theta(lam):
    return math.degrees(math.asin(lam / D))


def x_dvd(lam):
    """Where the ray of lam that reaches the middle of the lens leaves the DVD."""
    return LENS[1] - LENS[0] * math.tan(math.radians(theta(lam)))


def ray(lam):
    """The ray of lam drawn: from the DVD (inside the hole) at theta to the plane of the pupil."""
    th = math.radians(theta(lam))
    p0 = np.array([0.0, max(x_dvd(lam), -RH)])
    r = np.array([math.cos(th), math.sin(th)])
    return p0, p0 + ((LENS - p0) @ U) / (r @ U) * r


def lens_face(s):
    """The face of the lens on the side s (+1 towards the DVD), from x = -HL to HL."""
    xs = np.linspace(-HL, HL, 41) * s
    return [(ZL + s * (LC - x * x / (2 * RL)), x) for x in xs]


assert round(theta(400), 1) == 32.7 and round(theta(700), 1) == 71.1
assert round(CAM - HALF, 1) == 16.2 and round(CAM + HALF, 1) == 83.8
assert all(CAM - HALF < theta(lam) < CAM + HALF for lam in LAMS)
assert CAM - HALF < theta(589.29) < CAM + HALF and round(theta(589.29), 1) == 52.8
assert round(ZS, 1) == -335.6 and round(ZL - ZS, 1) == 333.0 and ZE - LT < ZS + LT < ZL - LC
assert [round(v, 2) for v in LENS] == [7.71, 9.19] and 10 <= DIST <= 15
assert round(x_dvd(400), 2) == 4.24 and round(x_dvd(700), 2) == -13.31
assert [lam for lam in LAMS if abs(x_dvd(lam)) >= RH] == [700]
assert all(np.allclose(ray(lam)[1], LENS) for lam in LAMS[:-1])
assert round(float(np.hypot(*(ray(700)[1] - LENS))), 2) == 0.28 < PUPIL / 2
assert abs(PHONE[0][0]) < 1e-9 and RH < PHONE[0][1] < RO and round(PHONE[0][1], 2) == 15.66
assert min(p[0] for p in PHONE) > -1e-9                     # in front of the DVD and of the tube
assert round(EDGE, 2) == 10.07
assert round(LC - HL ** 2 / (2 * RL), 2) == 0.78 and HL < RO

# the field of the camera, from the lens to the plane of the DVD
FIELD = [LENS, (0.0, LENS[1] - LENS[0] * math.tan(math.radians(CAM - HALF))),
         (0.0, LENS[1] - LENS[0] * math.tan(math.radians(CAM + HALF)))]
MAIN = (-400.0, -60.0, 100.0, 60.0)          # the main drawing
PART = (-6.0, -28.5, 28.0, 23.5)             # the part shown in the inset (z0, x0, z1, x1)
K = 4.0
T = inset((-230.0, -250.0), K, (PART[0], PART[1]))
R_ARC = 14.5                                 # the arc of 50 degrees, behind the back of the phone
assert R_ARC * math.cos(math.radians(CAM)) > 8.0 and R_ARC > 8.0 / math.cos(math.radians(CAM))
assert round(LENS[1] - (19.0 - LENS[0]) / math.tan(math.radians(CAM)), 1) == -0.3
LIGHT = "#FFF3C4"

ALT = ("A view from above, to scale except the slit. Two tubes, each 297 millimetres long, lie along the page, the "
       "inner one sliding in the outer one and sticking out of it at the left. A slit 0.1 millimetres wide closes "
       "the far end of the inner tube; light enters there and spreads in a pale fan to a lens at the near end of the"
       " outer tube, 333 millimetres from the slit. A black mask with a hole and a piece of DVD sit in front of the "
       "lens. A phone, a thin slab turned at an angle, rests its edge on the end of the tube, its lens about 1 "
       "centimetre from the disc. An inset below shows this end four times larger: coloured rays leave the DVD "
       "through the hole and meet in the lens of the phone, violet at 400 nanometres nearest the axis of the tubes "
       "and red at 700 nanometres the most slanted; a faint shaded wedge marks the field of the camera, and an arc "
       "marks the 50 degrees between the axis of the camera and the axis of the tubes.")


def parts(c, Tm, box, wide):
    """The tubes, the light, the lens, the mask, the DVD, the field, the rays and the phone, mapped by Tm and cut
    to box."""
    def poly(pts, **kw):
        cut = clip_poly(pts, box)
        if len(cut) > 2:
            c.polygon([Tm(p) for p in cut], **kw)

    def seg(p, q, **kw):
        s = clip_seg(p, q, box)
        if s is not None:
            c.segment(Tm(s[0]), Tm(s[1]), **kw)

    poly([(ZS, 0.0), (ZL, HL - 0.4), (ZL, -HL + 0.4)], fill=LIGHT, color=None)
    for s in (1, -1):
        seg((ZE - LT, s * RO), (ZE, s * RO), color="ink", width=style.CURVE)
        seg((ZS, s * RI), (ZS + LT, s * RI), color="ink", width=style.CTRL)
    poly(lens_face(1) + lens_face(-1), fill="accent!15", color="ink", width=style.CONSTR)
    cut = clip_poly(FIELD, (box[0], max(box[1], -RD), box[2], min(box[3], RD)))
    if len(cut) > 2:
        c.polygon([Tm(p) for p in cut], fill="accent!12", color=None)
    for s in (1, -1):
        poly([(ZE, s * RH), (-TD, s * RH), (-TD, s * RO), (ZE, s * RO)], fill="ink", color=None)
    poly([(-TD, -RD), (0.0, -RD), (0.0, RD), (-TD, RD)], fill="muted!60", color="ink", width=style.CONSTR)
    for lam in LAMS:
        p, q = ray(lam)
        seg(p, q, color=mix_hex([lam]), width=style.CURVE if wide else style.CTRL)
    poly(PHONE, fill="light", color="ink", width=style.CTRL)


@figure("e3-12-lab-setup", size=(W(1.0), 3.3), alt=ALT)
def lab_setup(c):
    ident = lambda p: np.asarray(p, float)  # noqa: E731
    # ------------------------------------------------------------------ the main drawing
    parts(c, ident, MAIN, wide=False)
    for s in (1, -1):
        c.segment((ZS, s * RI), (ZS, s * SLIT), color="ink", width=style.CURVE)
    c.arrow((ZS - 24.0, 0.0), (ZS - 2.0, 0.0), color="ink", width=style.VECTOR)
    c.polygon([(PART[0], PART[1]), (PART[2], PART[1]), (PART[2], PART[3]), (PART[0], PART[3])], color="muted",
              width=style.CONSTR, dash="dashed")
    c.text((ZS, RI), "slit, 0.1 mm", pos="above", gap=3)
    c.text(((ZS + ZE - LT) / 2, -RO), "inner tube, 297 mm", pos="below", gap=3)
    c.text((-150.0, RO), "outer tube, 297 mm", pos="above", gap=3)
    c.text(PHONE[1], "phone", pos="below", gap=3)
    # ------------------------------------------------------------------ the inset, four times larger
    corners = [T((PART[0], PART[1])), T((PART[2], PART[1])), T((PART[2], PART[3])), T((PART[0], PART[3]))]
    c.polygon(corners, fill="white", color="ink", width=style.AXIS)
    c.segment((PART[0], PART[1]), corners[3], color="muted", width=style.CONSTR)
    c.segment((PART[2], PART[1]), corners[2], color="muted", width=style.CONSTR)
    parts(c, T, PART, wide=True)
    # the camera axis in front of the lens; behind the phone, the 50 degrees between it and the tube axis
    c.segment(T(LENS), T((0.0, 0.0)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(T(LENS), T(LENS + (19.0, 0.0)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(T(LENS), T(LENS + 16.5 * U), color="muted", width=style.CTRL, dash="dashed")
    phis = np.radians(np.linspace(0.0, CAM, 31))
    c.path([T(LENS + R_ARC * np.array([math.cos(f), math.sin(f)])) for f in phis], color="ink", width=style.CTRL)
    mid = math.radians(CAM / 2)
    c.label(T(LENS + (R_ARC + 1.0) * np.array([math.cos(mid), math.sin(mid)])), r"50^\circ", pos="right", gap=1)
    c.circle(T(LENS), 0.8 * K, fill="ink", color="ink", width=style.CONSTR)
    # the labels of the inset
    c.text(T((PART[0], x_dvd(400))), "400 nm", pos="left", gap=3)
    c.text(T((PART[0], -RH)), "700 nm", pos="left", gap=3)
    c.text(T((0.3, -16.5)), "DVD", pos="right", gap=2)
    c.segment(T((ZE + TM / 2, -21.2)), T((2.6, -21.2)), color="ink", width=style.CONSTR)
    c.text(T((2.6, -21.2)), "mask", pos="right", gap=2)
    c.segment(T((ZL, -HL + 0.6)), T((2.6, -26.0)), color="ink", width=style.CONSTR)
    c.text(T((2.6, -26.0)), "lens", pos="right", gap=2)
    c.text(T((19.0, -11.0)), "phone", pos="center")
