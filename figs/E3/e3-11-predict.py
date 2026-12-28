"""E3, Chapter 11, fig:fop-predict. A question to answer before reading on, a side view not to scale.

A red laser at the left sends its beam along the axis to a slide that carries a grating of 100 lines per mm (its
lines run into the page; the slide is drawn edge on, with the lines as short dashes). A small double arrow beside
the slide shows that it can be moved sideways, across the beam; nothing is drawn of what happens when it moves.
From the grating three rays leave, the orders -1, 0 and 1, to a thin lens of f = 200 mm, which bends each of them
to a point of its focal plane, where a screen (an upright line) shows a row of dots: the orders 0 and +-1, and two
smaller dots of the orders +-2 at twice the height of the first, as they lie for the true small angles (13.0 and
26.0 mm). The angles are drawn far larger than they are. The order 1 meets the
focal plane at X = lambda f/d = 650 nm x 200 mm x 100 per mm = 13.0 mm (asserted), and the drawing puts each dot
at f tan(theta) of its drawn angle, so that the rays meet the screen at the dots; the distance from the middle dot
to the first is marked "13.0 mm".
"""

from _e3_03 import axis, lens
from _e3_07 import ray
from _e3_11 import LAM_MM, W
from phb.figlib import figure, style
from phb.figlib import physics as ph

X1 = LAM_MM * 200.0 * 100.0
assert round(X1, 1) == 13.0

XL0, XL1 = -3.3, -2.5          # the laser
XS = -1.5                      # the slide
SH = 0.62                      # half the height of the slide
XLENS, LH = 0.2, 0.8           # the lens and its half height
FD = 2.1                       # the focal length, drawn
XF = XLENS + FD
TAN1 = 0.24                    # tan(theta) of the order 1, drawn
DOT = FD * TAN1                # the drawn height of the first dot

ALT = ("A side view, not to scale. On the left a laser sends a red beam to the right, to a slide that carries a "
       "grating of 100 lines per mm; a small double arrow beside the slide shows that it can slide up and down, "
       "across the beam. Three rays leave the grating, one straight on and two at an angle up and down, and reach "
       "a lens of focal length 200 mm, which bends them to three points of its focal plane. There an upright "
       "screen shows a row of bright dots, the middle one on the axis and the first one on each side 13.0 mm away.")


@figure("e3-11-predict", size=(W(0.8), 1.95), alt=ALT)
def predict(c):
    axis(c, XS, XF + 0.15)
    # the laser and its beam
    c.rounded_rect(XL0, -0.1, XL1, 0.1, 0.04, color="ink", width=style.CTRL, fill="muted!45")
    c.text(((XL0 + XL1) / 2, 0.1), "laser", pos="above", gap=3)
    ray(c, (XL1, 0.0), (XS - 0.04, 0.0), at=0.55)
    # the slide, edge on, with the grating lines as dashes, and the double arrow
    c.path([(XS - 0.04, -SH), (XS + 0.04, -SH), (XS + 0.04, SH), (XS - 0.04, SH)], color="ink", width=style.CTRL,
           closed=True, fill="muted!20")
    c.segment((XS, -0.3), (XS, 0.3), color="ink", width=1.4, dash="densely dashed")
    c.arrow((XS - 0.22, 0.12), (XS - 0.22, 0.52), color="ink", width=style.VECTOR, both=True)
    c.text((XS, SH), "grating", pos="above", gap=3)
    c.text((XS, -SH), "100 lines per mm", pos="below", gap=3)
    # the three rays to the lens, and on to the focal plane
    for m in (-1, 0, 1):
        yl = m * (XLENS - XS) * TAN1
        ray(c, (XS, 0.0), (XLENS, yl), at=0.55)
        ray(c, (XLENS, yl), (XF, m * DOT), at=0.5)
    lens(c, XLENS, LH)
    c.text((XLENS, LH), "lens, f = 200 mm", pos="above", gap=3)
    # the screen in the focal plane, with its dots
    c.segment((XF, -1.12), (XF, 1.12), color="ink", width=style.CURVE)
    c.text((XF, 1.12), "focal plane", pos="above", gap=3)
    for m, r in ((0, 2.6), (1, 2.2), (-1, 2.2), (2, 1.5), (-2, 1.5)):
        c.point((XF, m * DOT), color="accent", r=r)
    ph.dimension(c, (XF + 0.25, DOT), (XF + 0.25, 0.0), r"13.0\ \mathrm{mm}", ext=False, color="ink")
    c.text(((XL0 + XL1) / 2, -0.1), "not to scale", pos="below", gap=5)
