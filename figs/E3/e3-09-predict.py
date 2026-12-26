"""E3, Chapter 9, fig:fpi-predict. A question to answer before reading on, not to scale: a laser beam meets two flat
mirrors that face each other a few millimetres apart; each reflects 99 percent of the light and absorbs none. A
meter behind the second mirror reads the light that gets through. The face of the meter shows only a "?": the reader
is asked to predict the reading, so no value is drawn.
"""

from _e3_07 import W, ray
from phb.figlib import figure, style

R_MIRROR = 0.99
assert round(1 - R_MIRROR, 2) == 0.01          # each mirror passes 1 percent and absorbs nothing

XL = -2.2                   # the front of the laser
X1, X2 = 0.0, 0.45          # the coated faces of the two mirrors
MT, MH = 0.1, 0.9           # the thickness and the height of a drawn mirror
XM = 2.0                    # the face of the meter

ALT = ("A sketch, not to scale. A laser on the left sends a beam to the right. It meets two flat mirrors that "
       "face each other a few millimetres apart, each marked R = 0.99. Behind the second mirror a meter reads the "
       "light that gets through; its face shows only a question mark.")


def mirror(c, x, face):
    """A mirror: a block of glass with its coated face at x, looking right (face = 1) or left (face = -1)."""
    x0, x1 = (x - MT, x) if face > 0 else (x, x + MT)
    c.path([(x0, -MH / 2), (x1, -MH / 2), (x1, MH / 2), (x0, MH / 2)], color="ink", width=style.CTRL,
           fill="muted!30", closed=True)
    c.segment((x, -MH / 2), (x, MH / 2), color="ink", width=2.0)


@figure("e3-09-predict", size=(W(0.8), 1.35), alt=ALT)
def predict(c):
    c.path([(XL - 0.9, -0.17), (XL, -0.17), (XL, 0.17), (XL - 0.9, 0.17)], color="ink", width=style.CTRL,
           fill="muted!45", closed=True)
    c.text((XL - 0.45, 0.17), "laser", pos="above", gap=3)
    mirror(c, X1, 1)
    mirror(c, X2, -1)
    ray(c, (XL, 0.0), (X1 - MT, 0.0), at=0.55)
    c.segment((X1, 0.0), (X2, 0.0), color="accent", width=style.CURVE)
    ray(c, (X2 + MT, 0.0), (XM, 0.0), at=0.55)
    c.label((X1 - MT / 2, -MH / 2), r"R = 0.99", pos="below left", gap=2)
    c.label((X2 + MT / 2, -MH / 2), r"R = 0.99", pos="below right", gap=2)
    c.text(((X1 + X2) / 2, MH / 2), "a few mm", pos="above", gap=3)
    # the meter: a box with a round face and a question mark
    c.path([(XM, -0.4), (XM + 0.8, -0.4), (XM + 0.8, 0.4), (XM, 0.4)], color="ink", width=style.CTRL,
           fill="muted!15", closed=True)
    c.circle((XM + 0.4, 0.0), 0.28, color="ink", width=style.CTRL, fill="white")
    c.label((XM + 0.4, 0.0), "?", pos="center", gap=0, math=False, size="large")
    c.text((XM + 0.4, 0.4), "meter", pos="above", gap=3)
