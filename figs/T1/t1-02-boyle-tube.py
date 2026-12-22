"""T1, Chapter 2, fig:gas-boyle-tube. Boyle's J-tube of 1662, not to scale.

A glass tube bent into a J: a short leg on the left, closed at the top, and a long leg on the right, open at the top.
Mercury fills the bend and stands higher in the long leg than in the short one, by the height h. Air is trapped in
the top of the short leg; its length l measures its volume. The pressure on the trapped air is that of the
atmosphere plus the column h.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

HG = tint("muted", 0.35)           # the mercury
XL, XR, W = 0.6, 2.0, 0.22         # the axes of the two legs and the bore
Y0 = 0.85                          # the axis of the bend
TOPL, TOPR = 2.1, 3.0              # the tops of the two legs
HL, HR = 1.3, 2.4                 # the mercury levels in the two legs

ALT = ("A sketch of a glass tube bent into the shape of a J. The short leg on the left is closed at the top and the "
       "long leg on the right is open. Mercury fills the bend and rises in both legs, higher in the long leg than in "
       "the short one by a height h. Above the mercury in the short leg is trapped air, of length l. The top of the "
       "long leg is open to the air.")


def leg(c, x, y_hg, top):
    c.polygon([(x - W / 2, Y0), (x + W / 2, Y0), (x + W / 2, y_hg), (x - W / 2, y_hg)], fill=HG, color=HG,
              width=style.CTRL)
    c.path([(x - W / 2, Y0), (x - W / 2, top)], color="ink", width=style.VECTOR)
    c.path([(x + W / 2, Y0), (x + W / 2, top)], color="ink", width=style.VECTOR)


@figure("t1-02-boyle-tube", size=(WIDE * 0.85, 2.9), alt=ALT)
def boyle_tube(c):
    # the bend, full of mercury: the region between two half circles about one centre
    mid = (XL + XR) / 2
    ro, ri = (XR - XL) / 2 + W / 2, (XR - XL) / 2 - W / 2
    ts = [math.pi + math.pi * k / 60 for k in range(61)]
    outer = [(mid + ro * math.cos(t), Y0 + ro * math.sin(t)) for t in ts]
    inner = [(mid + ri * math.cos(t), Y0 + ri * math.sin(t)) for t in reversed(ts)]
    c.polygon(outer + inner, fill=HG, color=HG, width=style.CTRL)
    c.path(outer, color="ink", width=style.VECTOR)
    c.path(inner, color="ink", width=style.VECTOR)
    leg(c, XL, HL, TOPL)
    leg(c, XR, HR, TOPR)
    c.path([(XL - W / 2, TOPL), (XL + W / 2, TOPL)], color="ink", width=style.VECTOR)
    c.polygon([(XL - W / 2, HL), (XL + W / 2, HL), (XL + W / 2, TOPL), (XL - W / 2, TOPL)],
              fill=tint("accent", 0.8), color=tint("accent", 0.8), width=style.CTRL)
    c.text((XL - W / 2, (HL + TOPL) / 2), "air", pos="left", gap=4)
    c.text((XR + W / 2, 1.0), "mercury", pos="right", gap=4)
    c.text((XR, TOPR), "open", pos="above", gap=2)
    ph.dimension(c, (XL + W / 2 + 0.12, HL), (XL + W / 2 + 0.12, TOPL), "l")
    c.path([(XL + W / 2, HL), (XR - W / 2, HL)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (XR + W / 2 + 0.3, HL), (XR + W / 2 + 0.3, HR), "h")
    c.path([(XR + W / 2, HL), (XR + W / 2 + 0.4, HL)], color="muted", width=style.CONSTR, dash="dashed")
