"""E3, Chapter 4, fig:opi-accommodation. Lengths in mm, the drawn eye of _e3_04 (24 mm long).
(a) The relaxed eye (the lens of P_LENS0): parallel rays at 0 and +-1.8 mm meet on the axis at the retina.
(b) A point 250 mm in front of the cornea, drawn X_OBJ = 28 mm in front, with a break in the axis. Inside the
eye the rays are traced as if they came from D_TRACE = 100 mm, so that the shift of the focus is larger than for
250 mm and can be seen. With the relaxed lens they would meet behind the retina (dashed, asserted); the bulged lens has the power
that brings them to the retina (eye_lens_power). The label gives the extra power of the eye in the text, 1/0.25 m =
4.0 D (ACC_NP, asserted); for the true point at 250 mm the lens alone needs about 5.8 D more, because it sits behind
the cornea (asserted between 4 and 6.5 D).
"""

import numpy as np

from _e3_04 import ACC_NP, EYE_L, EYE_RAY, LENS_H, LENS_X, P_LENS0, W, axis, eye, eye_lens_power, eye_trace, leader, ray
from _e3_04 import broken_axis
from phb.figlib import figure, style
from phb.figlib import physics as ph

D_TRUE = 1000 * 0.25        # mm, the near point
X_OBJ = -28.0               # the drawn place of the point
D_TRACE = 100.0             # the distance used for the rays inside the eye
H_CORNEA = 2.2              # mm, the height at which the outer rays from the point reach the cornea

ALT = ("Two sections of an eye, light coming from the left. (a) A relaxed eye: three parallel rays from a far object "
       "bend at the cornea and the lens and meet on the retina. (b) Rays spread from a point 25 centimetres in front "
       "of the eye, drawn closer than it is. With the relaxed lens they would meet behind the retina, shown dashed. The "
       "lens bulges, its relaxed outline shown dashed, so the power of the eye grows by 4.0 dioptres and the rays meet "
       "on the retina.")


@figure("e3-04-accommodation", size=(W(1.0), 1.75), panels=2, ratios=(38, 58), alt=ALT)
def accommodation(a, b):
    # (a) a far object, the relaxed eye
    axis(a, -11.0, 26.5)
    eye(a)
    for h in (EYE_RAY, 0.0, -EYE_RAY):
        pts, _ = eye_trace((-10.5, h), 0.0, P_LENS0, EYE_L)
        assert abs(pts[-1][1]) < 1e-9
        ray(a, pts[0], pts[1], width=style.VECTOR, at=0.45)
        a.path(pts[1:], color="accent", width=style.VECTOR)
    a.caption = "relaxed, a far object"

    # (b) a point at 25 cm
    broken_axis(b, X_OBJ - 1.0, 33.0, -14.0, 0.6, 0.8)
    d_lens = (eye_lens_power((-D_TRUE, 0.0), H_CORNEA / D_TRUE, EYE_L) - P_LENS0) * 1000
    assert ACC_NP == 4.0 and 4.0 < d_lens < 6.5, d_lens
    u0 = H_CORNEA / D_TRACE
    p_true = (-D_TRACE, 0.0)
    P_near = eye_lens_power(p_true, u0, EYE_L)
    eye(b, bulge=True, relaxed_dash=True)
    for sg in (1, -1):
        pts, _ = eye_trace(p_true, sg * u0, P_near, EYE_L)
        assert abs(pts[-1][1]) < 1e-9
        ray(b, (X_OBJ, 0.0), pts[1], width=style.VECTOR, at=0.3)
        b.path(pts[1:], color="accent", width=style.VECTOR)
        # the relaxed lens: the rays would meet behind the retina
        rp, slope = eye_trace(p_true, sg * u0, P_LENS0, EYE_L)
        xf = LENS_X - rp[2][1] / slope
        assert EYE_L + 3.0 < xf < 32.0, xf
        b.segment(rp[2], (xf, 0.0), color="accent", width=style.VECTOR, dash="dashed")
    ray(b, (X_OBJ, 0.0), (0.0, 0.0), width=style.VECTOR, at=0.3)
    b.segment((0.0, 0.0), (EYE_L, 0.0), color="accent", width=style.VECTOR)
    b.point((X_OBJ, 0.0))
    ph.dimension(b, (X_OBJ, -9.0), (0.0, -9.0), r"25\ \mathrm{cm}", offset=-1e-9, ext=False)
    for x in (X_OBJ, 0.0):
        b.segment((x, -0.8 if x == X_OBJ else -5.5), (x, -9.5), color="muted", width=style.CONSTR)
    leader(b, (LENS_X + 0.4, LENS_H - 0.6), (11.5, 13.0), r"+4.0\ \mathrm{D}", "above", math_=True)
    b.caption = "a point at 25 cm"
