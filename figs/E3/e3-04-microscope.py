"""E3, Chapter 4, fig:opi-microscope. Not to scale, in drawing units: the objective of f_o = 1.5 at x = 0, the tube
length L = 6 from F'_o to F_e, so I_1 is s_i = f_o + L = 7.5 behind the objective and the object O is
s_o = f_o (f_o + L)/L = 1.875 in front of it (thin_image, asserted); m_o = -L/f_o = -4. The eyepiece of f_e = 2.5 stands
f_e behind I_1, so I_1 lies at F_e. Three rays from the top of O, through the top, the centre and the bottom of the
objective, meet at the top of I_1 and leave the eyepiece parallel, at the slope of the ray from I_1 through the
centre of the eyepiece. They cross the axis together at the exit pupil, the image of the objective made by the
eyepiece (asserted), where the drawn eye of _e3_04 (scaled) has its pupil; the rays are drawn up to its cornea.
"""

import numpy as np

from _e3_04 import IRIS_X, W, axis, cornea_hit, eye, lens, obj, ray, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

FO, LT, FE = 1.5, 6.0, 2.5
SI = FO + LT
SO = FO * SI / LT
assert abs(thin_image(SO, FO) - SI) < 1e-12 and -SI / SO == -LT / FO
H0 = 0.3
H1 = -SI / SO * H0
XE = SI + FE                            # the eyepiece
XP = XE + thin_image(XE, FE)            # the exit pupil
S_EYE = 0.185                           # drawing units per mm of the eye
HALF_O, HALF_E = 1.5, 2.4

ALT = ("A compound microscope, not to scale. A small upright object O stands a little to the left of the focal point "
       "F o of the objective. Three rays from its top pass through the objective and meet again at the top of the "
       "real, inverted and larger image I 1, which lies at the distance L beyond the focal point F o prime. I 1 "
       "lies at the focal point F e of the eyepiece, so the rays leave the eyepiece parallel, slanting upwards, and "
       "cross the axis together at the eye.")


@figure("e3-04-microscope", size=(W(1.0), 1.6), alt=ALT)
def microscope(c):
    axis(c, -SO - 0.6, XP + 4.6)
    lens(c, 0.0, HALF_O)
    lens(c, XE, HALF_E)
    c.text((0.0, -HALF_O), "objective", pos="below")
    c.text((XE, -HALF_E), "eyepiece", pos="below")
    obj(c, -SO, H0)
    c.label((-SO, H0), "O", pos="above left")
    obj(c, SI, H1)
    c.label((SI, H1), "I_1", pos="below", math=True)
    c.point((-FO, 0.0), r"F_\mathrm{o}", pos="below left")
    c.point((FO, 0.0), r"F'_\mathrm{o}", pos="above")
    c.point((SI, 0.0), r"F_\mathrm{e}", pos="below right")
    X_EYE = XP - IRIS_X * S_EYE             # the pupil of the eye at the exit pupil
    P = eye(c, x0=X_EYE, s=S_EYE)
    slope_e = -H1 / FE
    for y in (1.3, 0.0, -1.3):
        top = np.array([-SO, H0])
        q0 = np.array([0.0, y])
        q1 = np.array([XE, H1 + (XE - SI) * (H1 - y) / SI])
        # through the exit pupil at the image of the point y of the objective
        yp = q1[1] + (XP - XE) * slope_e
        assert abs(yp - y * (-(XP - XE) / XE)) < 1e-9
        hit = cornea_hit(((XE - X_EYE) / S_EYE, q1[1] / S_EYE), slope_e)
        end = np.array(P(*hit))
        d = end - q1
        assert abs(d[1] - slope_e * d[0]) < 1e-9
        ray(c, top, q0, width=style.VECTOR, at=0.55)
        ray(c, q0, q1, width=style.VECTOR, at=0.3)
        ray(c, q1, end, width=style.VECTOR, at=0.5)
    # the tube length from F'_o to F_e
    ph.dimension(c, (FO, 1.95), (SI, 1.95), "L", offset=-1e-9, ext=False)
    for x, y0 in ((FO, 0.8), (SI, 0.15)):
        c.segment((x, y0), (x, 2.15), color="muted", width=style.CONSTR, dash="dotted")
