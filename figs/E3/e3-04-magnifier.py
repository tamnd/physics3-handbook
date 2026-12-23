"""E3, Chapter 4, fig:opi-magnifier. Lengths in mm, to scale, the cornea of the drawn eye of _e3_04 at the origin in
both panels (panel (b) at a larger scale); the object is H = 25 mm tall.
(a) The object at the near point, 250 mm from the eye: the ray from its top to the eye makes theta_0 = H/250.
(b) A converging lens of f = 100 mm (MAG_F) stands D_EYE = 40 mm in front of the eye, the object at its focal point
F. The rays from the top of the object leave the lens parallel, at the angle theta = H/f below the axis: the ray
through the centre of the lens goes straight on, and three rays reach the pupil (the middle one through the vertex of
the cornea). The relaxed eye (P_LENS0) brings them to one point of the retina. theta/theta_0 = 2.5 (asserted).
"""

import math

from _e3_04 import EYE_L, MAG_F, P_LENS0, W, axis, eye, eye_trace, lens, mark, obj, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 25.0
D_NP = 250.0
D_EYE = 40.0
XL = -D_EYE                 # the lens
XF = XL - MAG_F             # its focal point, where the object stands
TH0 = H / D_NP
TH = H / MAG_F
assert round(TH / TH0, 6) == 2.5

ALT = ("Two drawings of an object of height h and an eye. (a) The object stands 25 centimetres "
       "from the eye, at the near point. The ray from its top to the eye makes the small angle theta zero with the "
       "axis. (b) A converging lens of focal length 100 millimetres stands just in front of the eye, and the object "
       "sits at its focal point F. The rays from the top of the object leave the lens parallel to the ray through "
       "the centre of the lens, at the angle theta below the axis, 2.5 times theta zero. The relaxed eye brings "
       "them to one point of the retina.")



def _extension(c, x, y0, y1):
    c.segment((x, y0), (x, y1), color="muted", width=style.CONSTR)


@figure("e3-04-magnifier", size=(W(1.0), 3.55), panels=2, cols=1, share=False, alt=ALT)
def magnifier(a, b):
    # (a) at the near point
    axis(a, -D_NP - 8.0, EYE_L + 3.0)
    eye(a)
    obj(a, -D_NP, H)
    a.label((-D_NP, H / 2), "h", pos="left")
    pts, _ = eye_trace((-D_NP, H), -TH0, P_LENS0, EYE_L)
    assert abs(pts[1][0]) < 1e-6 and abs(pts[1][1]) < 1e-6
    ray(a, pts[0], pts[1], width=style.VECTOR, at=0.5)
    a.path(pts[1:], color="accent", width=style.VECTOR)
    mark(a, (0.0, 0.0), (-10.0, 0.0), (-D_NP, H), None, r=50.0)
    r_mm = 50.0 / 72.0 / 0.0187
    a.label((-r_mm, r_mm * TH0), r"\theta_0", pos="above right")
    ph.dimension(a, (-D_NP, -14.0), (0.0, -14.0), r"d_\mathrm{np} = 25\ \mathrm{cm}", offset=-1e-9, ext=False)
    _extension(a, -D_NP, -1.0, -15.5)
    _extension(a, 0.0, -6.0, -15.5)
    a.caption = "the object at the near point"

    # (b) with the magnifier
    axis(b, XF - 8.0, EYE_L + 3.0)
    lens(b, XL, 17.0)
    eye(b)
    obj(b, XF, H)
    b.label((XF, H / 2), "h", pos="left")
    b.point((XF, 0.0), "F", pos="below left")
    top = (XF, H)
    # the ray through the centre of the lens
    ray(b, top, (XL, 0.0), width=style.VECTOR, at=0.5)
    ray(b, (XL, 0.0), (XL + 30.0, -30.0 * TH), width=style.VECTOR, at=0.6)
    for y_eye in (1.8, 0.0, -1.8):
        y_lens = y_eye + D_EYE * TH
        # after the lens the slope is -TH for every ray from the top (the object is at F)
        assert abs((y_lens - H) / MAG_F - y_lens / MAG_F + TH) < 1e-12
        pts, _ = eye_trace((XL, y_lens), -TH, P_LENS0, EYE_L)
        ray(b, top, (XL, y_lens), width=style.VECTOR, at=0.5)
        b.path(pts, color="accent", width=style.VECTOR)
    mark(b, (XL, 0.0), (XL + 10.0, 0.0), (XL + 10.0, -10.0 * TH), r"\theta", r=47.0)
    ph.dimension(b, (XF, -20.0), (XL, -20.0), r"f = 100\ \mathrm{mm}", offset=-1e-9, ext=False)
    _extension(b, XF, -3.5, -21.5)
    _extension(b, XL, -17.6, -21.5)
    b.caption = "with a magnifier"
    assert math.isclose(MAG_F, 100.0)
