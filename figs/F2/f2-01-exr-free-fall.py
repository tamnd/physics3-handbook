"""F2, Chapter 1, fig:msr-exr-free-fall. A free fall timed by sound.

A ball falls 1.000 m from a hand to the floor. The phone lies on the floor 0.50 m from the point of landing; the
dashed lines are the paths of the two sounds, the click of the release and the bang of the landing, to the phone,
labelled 1.12 m and 0.50 m. The program checks that sqrt(1.000^2 + 0.50^2) rounds to 1.12 m.
"""

import math

from phb.figlib import figure, style, tint

H, D_LAND, D_REL = 1.000, 0.50, 1.12
assert round(math.hypot(H, D_LAND), 2) == D_REL

S = 1.6                                   # inches per metre

ALT = ("A hand at the top holds a ball over the floor; the ball is drawn again on the floor below. A dimension of "
       "1.000 m spans the fall. A phone lies on the floor to the right of the landing point. A dashed line from the "
       "ball in the hand to the phone is labelled 1.12 m, and a dashed line along the floor from the landing point to "
       "the phone is labelled 0.50 m.")


@figure("f2-01-exr-free-fall", size=(4.2, 2.3), alt=ALT)
def free_fall(c):
    top, x_ph = H * S, D_LAND * S
    c.segment((-0.9, 0.0), (x_ph + 0.6, 0.0), color="ink", width=style.CURVE)
    c.region([(-0.9, -0.1), (x_ph + 0.6, -0.1), (x_ph + 0.6, 0.0), (-0.9, 0.0)], color="muted", k=0.8)
    # the hand, a palm over the ball
    c.rounded_rect(-0.22, top + 0.08, 0.1, top + 0.2, 0.04, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.text((-0.06, top + 0.2), "hand", pos="above")
    c.circle((0, top), 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    c.circle((0, 0.07), 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    c.segment((0, top - 0.09), (0, 0.16), color="muted", width=style.CTRL, dash="dotted")
    c.arrow((-0.7, top), (-0.7, 0.0), color="muted", width=style.CTRL, both=True)
    c.label((-0.7, top / 2), r"1.000\ \mathrm{m}", pos="left", gap=2.0)
    # the phone
    c.polygon([(x_ph - 0.03, 0.0), (x_ph + 0.4, 0.0), (x_ph + 0.4, 0.06), (x_ph - 0.03, 0.06)], color="ink",
              width=style.VECTOR, fill=tint("muted", 0.85))
    c.text((x_ph + 0.26, 0.06), "phone", pos="above")
    # the two sounds
    c.segment((0.06, top - 0.03), (x_ph, 0.08), color="ink", width=style.CTRL, dash="dashed")
    c.label(((0.06 + x_ph) / 2, (top + 0.05) / 2), r"1.12\ \mathrm{m}", pos="right", gap=3.0)
    c.segment((0.08, 0.03), (x_ph - 0.03, 0.03), color="ink", width=style.CTRL, dash="dashed")
    c.label(((0.08 + x_ph) / 2, 0.0), r"0.50\ \mathrm{m}", pos="below", gap=9.0)
    c.text((0.1, top), "click", pos="right")
    c.text((-0.09, 0.07), "bang", pos="left")
