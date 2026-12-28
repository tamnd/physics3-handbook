"""E3, Chapter 12, fig:grt-lab-setup (lab lab:grt-dvd-spectrometer). The DVD spectrometer seen from above.

To scale except the slit, in millimetres; the page x is the axis z of the tube (the light goes along +z) and the page
y is the axis x along the DVD. The tube of black card is 297 mm long (the long side of an A4 sheet) and 30 mm
across; its walls run from z = -297 to z = -1.2. The slit closes the far end, at z = -297: two blade edges with a
gap drawn 3 mm wide (the true 0.1 mm would not show), labelled "slit, 0.1 mm"; a short arrow brings the light in.
The light from the slit spreads over the whole end of the tube (a pale fan). The piece of DVD, 40 mm across and drawn
1.2 mm thick, closes the near end, square to the tube, its face at z = 0.

The phone (the model of calc6.py and the text): the lens L sits at x = 14, z = 8, so about 1 cm in front of the DVD.
The camera axis is turned by 50 degrees from the axis of the tube and looks back at the DVD: from L it runs along
-u, u = (cos 50, sin 50) in (z, x), and meets the DVD at x = 14 - 8 tan 50 = 4.47 mm. The phone is a slab 8 mm thick,
its front face through L square to the camera axis (along v = (-sin 50, cos 50)); it reaches 10 mm from L on the
side of the tube and 70 mm the other way, and its back lies 8 mm behind the face. Its nearest corner lies at
z = 0.34 mm, in front of the DVD, so it crosses neither the DVD nor the tube (asserted).

The first order of the DVD, d = 740 nm lit square on: sin theta = lambda/d, so 400 nm leaves at 32.7 degrees and
700 nm at 71.1 degrees (asserted). The ray of the wavelength lambda that reaches L leaves the DVD at
x = 14 - 8 tan(theta), from 8.86 mm at 400 nm to -9.33 mm at 700 nm, all within |x| < 15 (inside the end of the
tube, asserted). The rays of 400, 450, ..., 700 nm are drawn in their colours (mix_hex). The field of the camera,
+-33.8 degrees about its axis, takes in the directions from 16.2 to 83.8 degrees from the axis of the tube
(asserted to hold all the rays and the D lines at 52.8 degrees); it is shaded faintly (accent!12, a polygon drawn
above the white of the inset) between L and the face of the DVD, for |x| up to 20 mm.

The inset, below, shows the near end four times larger: the part z from -1.6 to 28 mm, x from -11 to 27 mm, marked
by a dashed box in the main drawing and joined to it by two thin lines. Shapes are cut to that part (clip_poly,
clip_seg). In the inset the camera axis is dashed in front of the lens (the lens a dot), and a dashed line parallel
to the tube axis and the camera axis run from the lens through the phone and out behind it, where an arc of radius
14.5 mm (behind the back of the phone, asserted) marks the 50 degrees between them. The labels DVD, 400 nm and
700 nm stand at the left of the inset, beside the DVD, at the heights where the rays of 400 and 700 nm leave it.
The label phone of the inset stands in the white below the slab, at z = 19, x = -7 mm (the face of the phone
at z = 24 is at x = 0.6, asserted; the field and the rays lie at z < 6 there).
"""

import math

import numpy as np

from _e3_12b import W, clip_poly, clip_seg, inset, mix_hex
from phb.figlib import figure, style

D = 740.0                                    # the track spacing of the DVD (nm)
LT, RT = 297.0, 15.0                         # the length and the half width of the tube (mm)
TD, RD = 1.2, 20.0                           # the thickness and the half width of the DVD
LENS = np.array([8.0, 14.0])                 # (z, x) of the lens
CAM = 50.0                                   # the camera axis from the tube axis (degrees)
HALF = 33.8                                  # the half field of the camera
U = np.array([math.cos(math.radians(CAM)), math.sin(math.radians(CAM))])     # away from the DVD
V = np.array([-math.sin(math.radians(CAM)), math.cos(math.radians(CAM))])    # along the face, towards +x
PHONE = [LENS + 10 * V, LENS - 70 * V, LENS - 70 * V + 8 * U, LENS + 10 * V + 8 * U]
SLIT = 1.5                                   # the half gap of the slit as drawn
LAMS = list(range(400, 701, 50))


def theta(lam):
    return math.degrees(math.asin(lam / D))


def x_dvd(lam):
    """Where the ray of lam that reaches the lens leaves the DVD."""
    return LENS[1] - LENS[0] * math.tan(math.radians(theta(lam)))


assert round(theta(400), 1) == 32.7 and round(theta(700), 1) == 71.1
assert round(CAM - HALF, 1) == 16.2 and round(CAM + HALF, 1) == 83.8
assert all(CAM - HALF < theta(lam) < CAM + HALF for lam in LAMS)
assert CAM - HALF < theta(589.29) < CAM + HALF and round(theta(589.29), 1) == 52.8
assert all(abs(x_dvd(lam)) < RT for lam in LAMS)
assert round(x_dvd(400), 2) == 8.86 and round(x_dvd(700), 2) == -9.33
assert min(p[0] for p in PHONE) > 0.3                       # in front of the DVD and of the tube
assert round(LENS[1] - LENS[0] * math.tan(math.radians(CAM)), 2) == 4.47
assert 5 < LENS[0] < 15                                     # about 1 cm from the DVD

# the field of the camera, from the lens to the plane of the DVD
FIELD = [LENS, (0.0, LENS[1] - LENS[0] * math.tan(math.radians(CAM - HALF))),
         (0.0, LENS[1] - LENS[0] * math.tan(math.radians(CAM + HALF)))]
MAIN = (0.0, -31.5, 70.0, 30.0)              # the field is cut to this box in the main drawing
PART = (-1.6, -11.0, 28.0, 27.0)             # the part shown in the inset (z0, x0, z1, x1)
K = 4.0
T = inset((-110.0, -192.0), K, (PART[0], PART[1]))
R_ARC = 14.5                                 # the arc of 50 degrees, behind the back of the phone
assert R_ARC * math.cos(math.radians(CAM)) > 8.0 and R_ARC > 8.0 / math.cos(math.radians(CAM))
LIGHT = "#FFF3C4"
assert round(LENS[1] - (24.0 - LENS[0]) * math.tan(math.radians(90 - CAM)), 1) == 0.6   # the face above the label

ALT = ("A view from above, to scale except the slit. A long narrow tube, 297 millimetres long and 30 millimetres "
       "across, lies along the page. Its far end, at the left, is closed by a slit, 0.1 millimetres wide, and "
       "light enters there and spreads in a pale fan along the tube. Its near end, at the right, is closed by a "
       "piece of DVD, square to the tube. In front of the DVD stands a phone, a thin slab turned at an angle, its "
       "lens about 1 centimetre from the disc. An inset below shows this end four times larger: coloured rays "
       "from violet to red leave the DVD and meet in the lens, the violet ray at 400 nanometres nearest the axis "
       "of the tube and the red one at 700 nanometres the most slanted; a faint shaded wedge marks the field of "
       "the camera, and an arc marks 50 degrees between the axis of the camera and the axis of the tube.")


def phone_parts(c, Tm, box, wide):
    """The DVD, the walls near it, the field, the rays and the phone, mapped by Tm and cut to box."""
    def poly(pts, **kw):
        cut = clip_poly(pts, box)
        if len(cut) > 2:
            c.polygon([Tm(p) for p in cut], **kw)

    def seg(p, q, **kw):
        s = clip_seg(p, q, box)
        if s is not None:
            c.segment(Tm(s[0]), Tm(s[1]), **kw)

    cut = clip_poly(FIELD, (box[0], max(box[1], -RD), box[2], min(box[3], RD)))
    c.polygon([Tm(p) for p in cut], fill="accent!12", color=None)
    poly([(-TD, -RD), (0.0, -RD), (0.0, RD), (-TD, RD)], fill="muted!60", color="ink", width=style.CONSTR)
    for lam in LAMS:
        seg((0.0, x_dvd(lam)), LENS, color=mix_hex([lam]), width=style.CURVE if wide else style.CTRL)
    poly(PHONE, fill="light", color="ink", width=style.CTRL)


@figure("e3-12-lab-setup", size=(W(1.0), 2.85), alt=ALT)
def lab_setup(c):
    ident = lambda p: np.asarray(p, float)  # noqa: E731
    # ------------------------------------------------------------------ the main drawing
    c.polygon([(-LT, 0.0), (-TD, RT), (-TD, -RT)], fill=LIGHT, color=None)
    for s in (1, -1):
        c.segment((-LT, s * RT), (-TD, s * RT), color="ink", width=style.CURVE)
        c.segment((-LT, s * RT), (-LT, s * SLIT), color="ink", width=style.CURVE)
    c.arrow((-LT - 24.0, 0.0), (-LT - 2.0, 0.0), color="ink", width=style.VECTOR)
    phone_parts(c, ident, MAIN, wide=False)
    c.polygon([(PART[0], PART[1]), (PART[2], PART[1]), (PART[2], PART[3]), (PART[0], PART[3])], color="muted",
              width=style.CONSTR, dash="dashed")
    c.text((-LT, -RT), "slit, 0.1 mm", pos="below", gap=3)
    c.text((-200.0, RT), "tube, 297 mm", pos="above", gap=3)
    c.text(PHONE[1] + 4 * U, "phone", pos="right", gap=3)
    # ------------------------------------------------------------------ the inset, four times larger
    corners = [T((PART[0], PART[1])), T((PART[2], PART[1])), T((PART[2], PART[3])), T((PART[0], PART[3]))]
    c.polygon(corners, fill="white", color="ink", width=style.AXIS)
    c.segment((PART[0], PART[1]), corners[3], color="muted", width=style.CONSTR)
    c.segment((PART[2], PART[1]), corners[2], color="muted", width=style.CONSTR)
    phone_parts(c, T, PART, wide=True)
    # the camera axis in front of the lens; behind the phone, the 50 degrees between it and the tube axis
    c.segment(T(LENS), T((0.0, LENS[1] - LENS[0] * math.tan(math.radians(CAM)))), color="muted",
              width=style.CTRL, dash="dashed")
    c.segment(T(LENS), T(LENS + (19.0, 0.0)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(T(LENS), T(LENS + 16.5 * U), color="muted", width=style.CTRL, dash="dashed")
    phis = np.radians(np.linspace(0.0, CAM, 31))
    c.path([T(LENS + R_ARC * np.array([math.cos(f), math.sin(f)])) for f in phis], color="ink", width=style.CTRL)
    mid = math.radians(CAM / 2)
    c.label(T(LENS + (R_ARC + 1.0) * np.array([math.cos(mid), math.sin(mid)])), r"50^\circ", pos="right", gap=1)
    c.circle(T(LENS), 0.8 * K, fill="ink", color="ink", width=style.CONSTR)
    # the labels of the inset, at its left beside the DVD
    c.text(T((PART[0], 17.0)), "DVD", pos="left", gap=3)
    c.text(T((PART[0], x_dvd(400))), "400 nm", pos="left", gap=3)
    c.text(T((PART[0], x_dvd(700))), "700 nm", pos="left", gap=3)
    c.text(T((19.0, -7.0)), "phone", pos="center")
