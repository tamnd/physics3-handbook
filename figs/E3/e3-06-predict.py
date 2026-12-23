"""E3, Chapter 6, fig:frs-predict. A lamp, a sheet of clear glass drawn edge-on as a thin slab, and an eye.

(a) The eye looks down at the sheet along its normal, with the lamp just beside it, and sees a faint image of the
lamp, the mirror image of the lamp in the surface. (b) The eye looks at the sheet near grazing, at 85 degrees from
the normal (the dashed normal and the mark), and the lamp is moved to the other side, also at 85 degrees, so that
its light reflects into the eye (the law of reflection is asserted at the point of reflection). Both reflected rays
are drawn with the same weight, and the two images alike: the figure asks the reader to predict which is brighter.
"""

import math

import numpy as np

from _e3_06 import W, eye, lamp, mark, ray
from phb.figlib import figure, style


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


TH = 0.05                                       # the thickness of the sheet
GRAZE = 85.0
SB = 0.11                                       # the radius of a bulb
SE = 0.2                                        # the size of an eye

# (a): the bulb S, the eye's pupil E, the image S' of the bulb, and the point of reflection P
SA, EA = np.array([0.22, 0.85]), np.array([-0.2, 0.75])
SA_IMG = SA * (1, -1)
PA = np.array([SA_IMG[0] + (EA[0] - SA_IMG[0]) * (-SA_IMG[1]) / (EA[1] - SA_IMG[1]), 0.0])
# (b): the bulb and the eye both at 85 degrees from the normal at P = 0, 2.4 units away
D = 2.4
_s, _c = math.sin(math.radians(GRAZE)), math.cos(math.radians(GRAZE))
SB_, EB = D * np.array([_s, _c]), D * np.array([-_s, _c])
SB_IMG = SB_ * (1, -1)
PB = np.array([0.0, 0.0])


def _angle_from_normal(p, q):
    v = np.asarray(q, float) - p
    return math.degrees(math.atan2(abs(v[0]), v[1]))


# the law of reflection at both points; the bulbs and their images clear the sheet
assert abs(_angle_from_normal(PA, SA) - _angle_from_normal(PA, EA)) < 1e-9
assert abs(_angle_from_normal(PB, SB_) - GRAZE) < 1e-9 and abs(_angle_from_normal(PB, EB) - GRAZE) < 1e-9
assert SB_[1] - SB > 0.05 and -SB_IMG[1] - SB > TH + 0.03

ALT = ("Two drawings of a lamp, a thin sheet of glass seen edge-on, and an eye. (a) The eye is above the sheet and "
       "looks straight down along the normal, with the lamp just beside it. A ray from the lamp reflects off the sheet "
       "into the eye, and the eye sees a faint image of the lamp below the sheet. (b) The eye is far to the left, just "
       "above the sheet, and looks along it at 85 degrees from the dashed normal. The lamp is moved far to the right, "
       "also just above the sheet, so that its light reflects off the sheet into the eye; its image is drawn below the "
       "sheet. The rays in the two drawings are drawn alike.")


def _sheet(c, x0, x1, right=False):
    c.path([(x0, 0.0), (x1, 0.0), (x1, -TH), (x0, -TH)], color="ink", width=style.CTRL, closed=True,
           fill="muted!35")
    if right:
        c.text((x1, -TH / 2), "glass", pos="right", gap=4)
    else:
        c.text((x0, -TH), "glass", pos="below right", gap=3)


def _rays(c, s, p, e, img):
    """The ray from the bulb s to p and on to the pupil e, and the dashed line back to the image."""
    ray(c, s + SB * unit(p - s), p, color="accent", width=style.VECTOR, at=0.55)
    ray(c, p, e, color="accent", width=style.VECTOR, at=0.55)
    c.segment(img + SB * unit(p - img), p, color="muted", width=style.CONSTR, dash="dashed")


@figure("e3-06-predict", size=(W(0.75), 1.6), panels=2, ratios=(2.9, 5.5), alt=ALT)
def predict(a, b):
    _sheet(a, -1.4, 1.2, right=True)
    _rays(a, SA, PA, EA, SA_IMG)
    lamp(a, SA, s=SB, up=(0.0, -1.0))
    lamp(a, SA_IMG, s=SB, up=(0.0, 1.0), dash="dashed", fill="accent!12")
    eye(a, EA + SE * np.array([0.0, 1.0]), (0.0, -1.0), s=SE)
    a.text(SA + (SB, 0.0), "lamp", pos="right", gap=4)
    a.text(EA + (-0.5 * SE, SE), "eye", pos="left", gap=4)
    a.text(SA_IMG + (SB, 0.0), "faint image", pos="right", gap=4)
    a.caption = "along the normal"

    _sheet(b, -2.6, 2.6)
    b.segment((0.0, 0.0), (0.0, 1.05), color="muted", width=style.CTRL, dash="dashed")
    _rays(b, SB_, PB, EB, SB_IMG)
    lamp(b, SB_, s=SB, up=unit(PB - SB_))
    lamp(b, SB_IMG, s=SB, up=unit(PB - SB_IMG), dash="dashed", fill="accent!12")
    d = unit(PB - EB)
    eye(b, EB - SE * d, d, s=SE)
    mark(b, PB, (0.0, 1.0), EB, r"85^\circ", r=24)
    b.text(SB_ + (0.0, SB), "lamp", pos="above", gap=3)
    b.text(EB - SE * d + (0.0, 0.6 * SE), "eye", pos="above", gap=3)
    b.text(SB_IMG + (0.0, -SB), "image", pos="below", gap=3)
    b.caption = "near grazing"
