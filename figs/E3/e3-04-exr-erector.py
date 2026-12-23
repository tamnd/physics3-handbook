"""E3, Chapter 4, fig:opi-exr-erector (exercise exr:opi-erector). Not to scale, in drawing units, 1 unit = 50 mm for the
third lens: the objective (f_o = 5) at x = 0 makes the inverted image I_1 of a far point in its focal plane, x = 5; the
third lens of f = 1 (50 mm) stands 2 (100 mm) behind I_1 and makes the upright image I_2 2 (100 mm) behind itself
(thin_image, asserted); the eyepiece (f = 0.8) stands its focal length behind I_2, so the rays leave it parallel. A
beam from a far point at the angle 0.12 below the axis (rays at 1, 0 and -1 on the objective) is traced through the
three thin lenses. The figure shows the data of the exercise only: no magnification and no length of the tube.
"""

import numpy as np

from _e3_04 import W, axis, lens, obj, ray, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

FO, F3, FE, TH = 5.0, 1.0, 0.8, 0.12
X3 = FO + 2.0
X2 = X3 + thin_image(2.0, F3)
XE = X2 + FE
H1 = -FO * TH
H2 = -thin_image(2.0, F3) / 2.0 * H1
X0, X1 = -2.6, XE + 1.6
HO, H3, HE = 1.1, 1.45, 1.5
assert abs(X2 - X3 - 2.0) < 1e-12 and H1 < 0 < H2

ALT = ("A telescope for use on land, not to scale. A parallel beam from a far point comes down at a small angle. The "
       "objective makes an upside down image I 1. A third lens, of focal length 50 millimetres, stands 100 "
       "millimetres behind I 1 and makes the image I 2, the right way up, 100 millimetres behind itself. The rays "
       "spread from I 2 to the eyepiece, which sends them out parallel.")


def _through(y, x0, h0, x1, h1, x):
    """The height at x of the line from (x0, h0) to (x1, h1)."""
    return h0 + (x - x0) * (h1 - h0) / (x1 - x0)


@figure("e3-04-exr-erector", size=(W(1.0), 1.75), alt=ALT)
def erector(c):
    axis(c, X0 - 0.2, X1 + 0.2)
    lens(c, 0.0, HO)
    lens(c, X3, H3)
    lens(c, XE, HE)
    c.text((0.0, -HO), "objective", pos="below")
    c.label((X3, H3), r"f = 50\ \mathrm{mm}", pos="above")
    c.text((X3, H3 + 0.42), "third lens", pos="above")
    c.text((XE, HE), "eyepiece", pos="above")
    obj(c, FO, H1)
    c.label((FO, H1), "I_1", pos="below left")
    obj(c, X2, H2)
    c.label((X2, H2), "I_2", pos="above left")
    s_out = -H2 / FE                       # the slope of the ray from the top of I_2 through the eyepiece centre
    for y in (1.0, 0.0, -1.0):
        q3 = np.array([X3, _through(y, 0.0, y, FO, H1, X3)])
        qe = np.array([XE, _through(y, X3, q3[1], X2, H2, XE)])
        # the slopes after the third lens and the eyepiece, from the thin lens rule
        s3 = (H1 - y) / FO - q3[1] / F3
        assert abs(s3 - (H2 - q3[1]) / (X2 - X3)) < 1e-12
        assert abs(s3 - qe[1] / FE - s_out) < 1e-12
        ray(c, (X0, y - X0 * TH), (0.0, y), width=style.VECTOR, at=0.5)
        ray(c, (0.0, y), q3, width=style.VECTOR, at=0.4)
        ray(c, q3, qe, width=style.VECTOR, at=0.3)
        ray(c, qe, qe + (X1 - XE) * np.array([1.0, s_out]), width=style.VECTOR, at=0.6)
    yd = -1.95
    ph.dimension(c, (FO, yd), (X3, yd), r"100\ \mathrm{mm}", offset=-1e-9, ext=False)
    ph.dimension(c, (X3, yd), (X2, yd), r"100\ \mathrm{mm}", offset=-1e-9, ext=False)
    for x, y0 in ((FO, H1 - 0.45), (X3, -H3 - 0.05), (X2, -0.15)):
        c.segment((x, y0), (x, yd - 0.2), color="muted", width=style.CONSTR, dash="dotted")
