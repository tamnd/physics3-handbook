"""E3, Chapter 9, fig:fpi-lab-setup. The set-up of the lab with a glass plate, seen from the side, not to scale.

From the left: a laser pointer (a box), a short lens, and a white card standing upright with a small hole at the
height of the beam. The lens brings the beam to a focus in the hole. Right of the card the light spreads as a cone to
an upright glass plate (two faces, some thickness) a distance L away. The light reflected by the front face goes
back to the right face of the card; dashed lines continue the reflected rays behind the plate, where they meet in
the image of the focus, a distance L behind the plate and D = 2L from the card. A ray that meets the plate at the
height h comes back to the card at the height 2h (asserted for the drawn rays). Three pairs of rays are drawn, to
the first three dark rings; their heights on the card go as sqrt(p - 1 + q) with q = 0.37, the excess of the lab
(tbl:fpi-lab-rings), so the rings crowd outwards as in fig:fpi-lab-rings. In the drawing L = 2.2 and the card is 2.8
high; the real L is 1.00 m and the rings are a few centimetres across. The reflection from the back face, almost
the same, is left out.
"""

import math

import numpy as np

from _e3_09b import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 2.2                     # card to plate, drawn
XC, TC = 0.0, 0.07          # the right face of the card and its thickness
HC, HOLE = 1.4, 0.07        # half the height of the card, half the hole
XP, TP, HP = XC + L, 0.14, 1.3   # the front face of the plate, its thickness, half its height
XI = XP + L                 # the image of the focus
Q = 0.37
YR = [0.75 * math.sqrt(p - 1 + Q) for p in (1, 2, 3)]    # the dark rings on the card
assert all(y < HC - 0.1 for y in YR) and abs(XI - XC - 2 * L) < 1e-12
for y in YR:                # a ray to the plate at y/2 comes back to the card at y, and points back to the image
    h = y / 2
    assert abs(h + (XC - XP) * (-h / L) - y) < 1e-12
    assert abs(h + (XI - XP) * (-h / L)) < 1e-12
XL0, XL1, HL = -2.4, -1.3, 0.2  # the laser pointer
XLENS, HLENS = -0.75, 0.32
BW = 0.07                   # half the width of the laser beam

ALT = ("A sketch of the set-up from the side, not to scale. On the left a laser pointer sends its beam through a "
       "short lens, which brings it to a focus in a small hole in an upright white card. Right of the card the "
       "light spreads as a cone to an upright glass plate a distance L away. The reflected rays come back to the "
       "card, where dark rings are marked on both sides of the hole. Dashed lines continue the reflected rays "
       "behind the plate; they meet in the image of the focus, a distance L behind the plate. The image is the "
       "distance D = 2L from the card.")


@figure("e3-09-lab-setup", size=(W(1.0), 2.5), alt=ALT)
def lab_setup(c):
    # the laser, the beam and the lens
    c.path([(XL0, -HL), (XL1, -HL), (XL1, HL), (XL0, HL)], color="ink", width=style.CTRL, fill="muted!45",
           closed=True)
    c.text((0.5 * (XL0 + XL1), -HL), "laser pointer", pos="below", gap=3)
    c.polygon([(XL1, -BW), (XLENS, -BW), (XC, 0.0), (XLENS, BW), (XL1, BW)], fill="accent!30", color=None)
    for s in (1, -1):
        c.segment((XL1, s * BW), (XLENS, s * BW), color="accent", width=style.CTRL)
        c.segment((XLENS, s * BW), (XC, 0.0), color="accent", width=style.CTRL)
    ys = np.linspace(-HLENS, HLENS, 25)
    lens = ([(XLENS + 0.07 * (1 - (y / HLENS) ** 2) + 0.01, y) for y in ys]
            + [(XLENS - 0.07 * (1 - (y / HLENS) ** 2) - 0.01, y) for y in ys[::-1]])
    c.region(lens, color="muted", k=0.75, edge="ink", width=style.CTRL)
    c.text((XLENS, HLENS), "lens", pos="above", gap=3)
    # the cone to the plate, the rays back to the card, and their continuations to the image
    hmax = 0.5 * YR[-1] + 0.08
    c.polygon([(XC, 0.0), (XP, hmax), (XP, -hmax)], fill="accent!15", color=None)
    for s in (1, -1):
        for y in YR:
            h = s * y / 2
            ray(c, (XC, 0.0), (XP, h), width=style.CTRL, at=0.5)
            ray(c, (XP, h), (XC, s * y), width=style.CTRL, at=0.45)
            c.segment((XP, h), (XI, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    # the card with its hole, and the dark rings on its right face
    for y0, y1 in ((HOLE, HC), (-HC, -HOLE)):
        c.path([(XC - TC, y0), (XC, y0), (XC, y1), (XC - TC, y1)], color="ink", width=style.CTRL, fill="white",
               closed=True)
    for s in (1, -1):
        for y in YR:
            c.polygon([(XC - TC, s * y - 0.035), (XC + 0.02, s * y - 0.035), (XC + 0.02, s * y + 0.035),
                       (XC - TC, s * y + 0.035)], fill="ink", color=None)
    c.text((XC - TC - 0.08, HC - 0.12), "card", pos="left", gap=2)
    c.text((XC - TC - 0.08, YR[1]), "dark rings", pos="left", gap=2)
    c.point((XC, 0.0), color="accent", r=1.6)
    c.segment((XC - 0.04, -0.03), (XC - 0.35, -0.45), color="ink", width=style.CONSTR)
    c.text((XC - 0.35, -0.45), "focus", pos="below left", gap=0)
    # the plate
    c.region([(XP, -HP), (XP + TP, -HP), (XP + TP, HP), (XP, HP)], color="muted", k=0.75, edge="ink",
             width=style.CTRL)
    c.text((XP + TP + 0.08, HP - 0.12), "glass plate", pos="right", gap=2)
    # the image of the focus
    c.point((XI, 0.0), color="muted", r=1.6)
    c.text((XI, 0.0), "image of focus", pos="right", gap=4)
    # the distances
    yt, yb = HC + 0.32, -HC - 0.32
    for p, q in (((XC, HC + 0.04), (XC, yt + 0.06)), ((XC, -HC - 0.04), (XC, yb - 0.06)),
                 ((XP, HP + 0.04), (XP, yt + 0.06)), ((XI, 0.1), (XI, yt + 0.06)), ((XI, -0.1), (XI, yb - 0.06))):
        c.segment(p, q, color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (XC, yt), (XP, yt), "L", ext=False)
    ph.dimension(c, (XP, yt), (XI, yt), "L", ext=False)
    ph.dimension(c, (XI, yb), (XC, yb), "D = 2L", ext=False)
