"""E3, Chapter 3, fig:lns-lab-setup (lab:lns-torch-focal-length). The set-up of the lab seen from the side, not to
scale, in units of the drawing. The phone stands on its edge on a stack of books with its torch facing the lens; a
piece of foil with a cut-out arrow covers the torch and is the object, 0.25 tall. The lens of focal length 1.31 stands
in a clip at s_o = 2.74 from the arrow; the card stands at s_i = thin_image(s_o, f) = 2.51 behind the lens and shows
the image, upside down with the magnification -0.92 (asserted). Two rays from the tip of the arrow, one through the
middle of the lens and one parallel to the axis and then through F', meet at the tip of the image.
"""

import numpy as np

from _e3_03 import W, glass, magnification, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

AX = 1.9                       # the height of the axis above the table
XO, HO = -1.34, 0.25           # the arrow on the foil
XL, HALF, FL = 1.4, 0.45, 1.31  # the lens
SO = XL - XO
SI = thin_image(SO, FL)
HI = HO * magnification(SO, SI)
XC = XL + SI                   # the face of the card
assert round(SO, 2) == 2.74 and round(SI, 2) == 2.51 and round(HI / HO, 2) == -0.92


def lens_at(c, x, y, half, b):
    ys = np.linspace(-half, half, 41)
    right = [(x + b * (1 - (t / half) ** 2) + 0.02 * half, y + t) for t in ys]
    left = [(x - b * (1 - (t / half) ** 2) - 0.02 * half, y + t) for t in ys[::-1]]
    pts = right + left
    glass(c, pts)
    c.polygon(pts, color="ink", width=style.VECTOR)


def rect(c, x0, y0, x1, y1, k=None, fill="muted"):
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if k is not None:
        c.region(pts, color=fill, k=k)
    c.polygon(pts, color="ink", width=style.CTRL)


ALT = ("A side view of the lab, not to scale. On the left a phone stands on its edge on a stack of books. Foil with a "
       "cut-out arrow covers its torch, which faces right. In the middle a lens stands upright in a clip. On the "
       "right a white card on a stand shows the image of the arrow, upside down. A ruler lies along the table. The "
       "object distance s o runs from the arrow to the middle of the lens, and the image distance s i from the lens "
       "to the card.")


@figure("e3-03-lab-setup", size=(W(1.0), 2.1), alt=ALT)
def lab_setup(c):
    c.view(-4.1, 5.15, -0.35, 3.2)
    ph.ground(c, -3.7, 4.9, y=0.0)
    rect(c, XO, 0.0, 4.6, 0.09, k=0.9)
    for i, x in enumerate(np.arange(XO, 4.6, 0.2)):
        c.segment((x, 0.09), (x, 0.05 if i % 5 else 0.0), color="ink", width=style.CONSTR)
    for x0, y0, x1, y1 in ((-3.3, 0.0, -1.2, 0.42), (-3.15, 0.42, -1.3, 0.86), (-3.25, 0.86, -1.25, 1.3)):
        rect(c, x0, y0, x1, y1, k=0.85)
    c.rounded_rect(-1.58, 1.3, -1.42, 2.5, 0.04, color="ink", width=style.VECTOR, fill="muted!45")
    rect(c, -1.42, AX - 0.24, -1.37, AX + 0.36, k=0.7)
    c.arrow((XO, AX), (XO, AX + HO), color="ink", width=style.VECTOR)
    c.segment((XO + 0.01, AX), (XC + 0.4, AX), color="muted", width=style.CTRL, dash="dash dot")
    rect(c, XL - 0.25, 0.09, XL + 0.25, 0.2, k=0.75)
    rect(c, XL - 0.03, 0.2, XL + 0.03, AX - HALF + 0.06, k=0.75)
    lens_at(c, XL, AX, HALF, 0.06)
    rect(c, XL - 0.1, AX - HALF - 0.08, XL + 0.1, AX - HALF + 0.08, k=0.6)
    rect(c, XC - 0.2, 0.09, XC + 0.3, 0.2, k=0.75)
    rect(c, XC + 0.02, 0.2, XC + 0.08, AX - 0.5, k=0.75)
    c.polygon([(XC, AX - 0.5), (XC + 0.06, AX - 0.5), (XC + 0.06, AX + 0.5), (XC, AX + 0.5)], color="ink",
              width=style.VECTOR, fill="white")
    tip, img = np.array([XO, AX + HO]), np.array([XC, AX + HI])
    c.arrow((XC - 0.02, AX), (XC - 0.02, AX + HI), color="ink", width=style.VECTOR)
    c.segment(tip, img, color="accent", width=style.CTRL)
    c.segment(tip, (XL, AX + HO), color="accent", width=style.CTRL)
    fp = np.array([XL + FL, AX])
    assert abs(AX + HO + (img[0] - XL) * (fp[1] - AX - HO) / FL - img[1]) < 1e-9
    c.segment((XL, AX + HO), img, color="accent", width=style.CTRL)
    yd = 2.85
    for x, y in ((XO, AX + HO + 0.08), (XL, AX + HALF + 0.03), (XC + 0.03, AX + 0.53)):
        c.segment((x, y), (x, yd + 0.1), color="muted", width=style.CONSTR)
    ph.dimension(c, (XO, yd), (XL, yd), r"s_\mathrm{o}")
    ph.dimension(c, (XL, yd), (XC + 0.03, yd), r"s_\mathrm{i}")
    c.text((-1.62, 2.25), "phone", pos="left")
    c.text((-3.35, 0.65), "books", pos="left")
    c.text((-1.36, AX - 0.28), "foil", pos="below right")
    c.text((XL + 0.1, AX + HALF + 0.02), "lens", pos="right")
    c.text((XL - 0.06, 0.85), "clip", pos="left")
    c.text((XC + 0.1, AX + 0.3), "card", pos="right")
    c.text((2.65, 0.09), "ruler", pos="above")
    c.text((-3.9, 2.95), "not to scale", pos="right")
