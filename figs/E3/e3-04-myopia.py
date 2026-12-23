"""E3, Chapter 4, fig:opi-myopia. Lengths in mm, not to scale: the far point FP is drawn D_FP = 90 mm in front of the
cornea (it is 0.50 m), with a break in the axis.
The short-sighted eye is the drawn eye of _e3_04 with the relaxed lens of the normal eye (P_LENS0), made longer: its
retina lies at L_M, where the rays from the drawn FP meet (eye_trace).
(a) Parallel rays meet 24 mm behind the cornea, in front of the retina, and spread again.
(b) A diverging lens G mm in front of the cornea, of focal length -(D_FP - G) in the drawing (-2.0 D, -0.50 m, in the
text): the parallel rays leave it as if they came from FP (dashed), and the eye brings them to the retina (asserted).
"""

from _e3_04 import (EYE_L, EYE_RAY, FP_MYOPE, LENS_X, P_CONTACT, P_LENS0, W, axis, broken_axis, eye, eye_trace, lens,
                    ray)
from phb.figlib import figure, style
from phb.figlib import physics as ph

D_FP = 90.0          # the drawn distance of FP
G = 4.0              # the drawn gap from the lens to the cornea
X_START = -40.0      # where the parallel rays start
X_BREAK = -62.0

assert FP_MYOPE == 0.50 and P_CONTACT == -2.0


def _focus(h):
    pts, sl = eye_trace((-G, h), h / (D_FP - G), P_LENS0, EYE_L)
    return LENS_X - pts[2][1] / sl


L_M = _focus(EYE_RAY)
assert 28.0 < L_M < 30.0 and abs(_focus(-EYE_RAY) - L_M) < 1e-9

ALT = ("Two sections of a short-sighted eye, longer than a normal one, not to scale. (a) Parallel rays from a far "
       "object meet in front of the retina and spread again, so they make a blur on it. The far point FP is marked "
       "0.50 metres in front of the eye. (b) A diverging lens of minus 2.0 dioptres stands just in front of the eye. "
       "The parallel rays leave it spreading, as if they came from FP, shown by dashed lines, and the relaxed eye "
       "brings them to a focus on the retina.")


def _fp(c):
    broken_axis(c, -D_FP - 4.0, L_M + 3.0, X_BREAK, 0.6, 0.8)
    c.point((-D_FP, 0.0), r"\mathrm{FP}", pos="above")
    ph.dimension(c, (-D_FP, -9.0), (0.0, -9.0), r"0.50\ \mathrm{m}", offset=-1e-9, ext=False)
    c.segment((-D_FP, -0.8), (-D_FP, -9.5), color="muted", width=style.CONSTR)
    c.segment((0.0, -5.5), (0.0, -9.5), color="muted", width=style.CONSTR)


@figure("e3-04-myopia", size=(W(1.0), 2.75), panels=2, cols=1, alt=ALT)
def myopia(a, b):
    # (a) parallel rays meet in front of the retina
    _fp(a)
    eye(a, L=L_M)
    for h in (EYE_RAY, 0.0, -EYE_RAY):
        pts, sl = eye_trace((X_START, h), 0.0, P_LENS0, L_M)
        if h:
            assert abs(LENS_X - pts[2][1] / sl - EYE_L) < 1e-9
        ray(a, pts[0], pts[1], width=style.VECTOR, at=0.45)
        a.path(pts[1:], color="accent", width=style.VECTOR)
    a.caption = "without a lens"

    # (b) the diverging lens
    _fp(b)
    eye(b, L=L_M)
    lens(b, -G, 5.0, kind="concave", bulge=0.9)
    b.label((-G, 5.0), r"-2.0\ \mathrm{D}", pos="above")
    for h in (EYE_RAY, 0.0, -EYE_RAY):
        ray(b, (X_START, h), (-G, h), width=style.VECTOR, at=0.45)
        pts, _ = eye_trace((-G, h), h / (D_FP - G), P_LENS0, L_M)
        assert abs(pts[-1][1]) < 1e-9
        b.path(pts, color="accent", width=style.VECTOR)
        if h:
            b.segment((-D_FP, 0.0), (-G, h), color="accent", width=style.CTRL, dash="dashed")
    b.caption = "with a diverging lens"
