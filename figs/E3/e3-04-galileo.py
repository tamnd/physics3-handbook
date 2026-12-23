"""E3, Chapter 4, fig:opi-galileo. Not to scale, in drawing units: the objective of f_o = 6 at x = 0, the diverging
eyepiece of f_e = -1.5 at f_o + f_e = 4.5. A parallel beam at the angle theta = 0.12 below the axis (rays at the heights
1, 0 and -1 on the objective) heads for the image I at (f_o, -f_o theta), dashed beyond the eyepiece. I lies at the
focal point of the eyepiece, |f_e| behind it, so the rays leave parallel, at the slope of the ray aimed at I through the
centre of the eyepiece, -f_o theta/|f_e| = -0.48: below the axis, the same side as the beam that came in (thin lens,
asserted).
"""

import numpy as np

from _e3_04 import W, axis, lens, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

FO, FE, TH = 6.0, -1.5, 0.12
XE = FO + FE
HI = -FO * TH
SLOPE = HI / (FO - XE)                     # the slope of the ray from the centre of the eyepiece, aimed at I
HO, HE = 1.15, 1.1
X0 = -3.0
X1 = XE + 3.2
assert abs(FO - XE - abs(FE)) < 1e-12 and abs(SLOPE + 0.48) < 1e-12

ALT = ("Galileo's telescope, not to scale. A parallel beam from a far point comes down at a small angle to the axis. "
       "The objective makes it converge towards a point I below the axis. Before the rays get there, a diverging "
       "eyepiece, at the distance of its focal length in front of I, makes them parallel again. They leave going "
       "down at a larger angle, on the same side of the axis as the beam that came in, so the image is upright.")


@figure("e3-04-galileo", size=(W(1.0), 1.6), alt=ALT)
def galileo(c):
    axis(c, X0 - 0.2, X1 + 0.2)
    lens(c, 0.0, HO)
    lens(c, XE, HE, kind="concave", bulge=0.22)
    c.text((0.0, -HO), "objective", pos="below")
    c.text((XE, HE), "eyepiece", pos="above")
    for y in (1.0, 0.0, -1.0):
        q = np.array([XE, y + XE * (HI - y) / FO])
        # the thin lens of -1.5: the slope after it is the slope before it minus q/f
        s_in = (HI - y) / FO
        s_out = s_in - q[1] / FE
        assert abs(s_out - SLOPE) < 1e-12
        ray(c, (X0, y - X0 * TH), (0.0, y), width=style.VECTOR, at=0.5)
        ray(c, (0.0, y), q, width=style.VECTOR, at=0.45)
        c.segment(q, (FO, HI), color="accent", width=style.CTRL, dash="dashed")
        ray(c, q, q + (X1 - XE) * np.array([1.0, SLOPE]), width=style.VECTOR, at=0.6)
    c.point((FO, HI), "I", pos="right")
    # |f_e| from the eyepiece to the plane of I
    ph.dimension(c, (XE, 0.55), (FO, 0.55), r"|f_\mathrm{e}|", offset=-1e-9, ext=False)
    c.segment((FO, HI + 0.12), (FO, 0.75), color="muted", width=style.CONSTR, dash="dotted")
