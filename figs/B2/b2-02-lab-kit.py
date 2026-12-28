"""B2, Chapter 2, fig:ebl-lab-kit, Section 6 (lab:ebl-black-can). The set-up of the lab, to scale, in centimetres, seen
along the axes of the cans. Two black cans of 330 mL, 6.6 cm across and 11.5 cm long (seen end on, as circles), lie
on blocks of foam 10 cm wide and 4 cm high, each with a probe whose cable runs to the logger. A card 35 cm high
stands 8 cm to the left of the second block, so that its shadow covers the right can. A ruler of 30 cm stands upright
on the left and casts a shadow of 30 cm, since the rays are drawn for a Sun 45 degrees high. The ray through the top
of the card shows the edge of its shadow, which passes above the can in the shade."""

import math

from phb.figlib import figure  # noqa: E402

E = 45.0                         # degrees, the height of the Sun in the drawing
R_CAN, FOAM_W, FOAM_H = 3.3, 10.0, 4.0
SUN_X, SHADE_X, CARD_X, CARD_H = 50.0, 92.0, 79.0, 35.0
RULER_X, RULER_H = 6.0, 30.0
SLOPE = math.tan(math.radians(E))
SHADOW = RULER_H / SLOPE
# the edge of the shadow of the card passes above the top of the can in the shade, at its right edge
EDGE = CARD_H - (SHADE_X + R_CAN - CARD_X) * SLOPE
assert round(SHADOW, 6) == 30.0 and EDGE > FOAM_H + 2 * R_CAN + 4
# the ray that grazes the top of the card must not touch the can in the sun
assert CARD_H - (SUN_X - CARD_X) * SLOPE > 0

ALT = ("A side view, to scale, of level ground. On the left a ruler stands upright, and its shadow reaches 30 cm "
       "to the right, where an arc marks the angle e between the ground and the ray past the top of the ruler. "
       "In the middle a black can, seen end on as a circle, lies on a block of foam in the sunlight. On the right "
       "a tall card stands upright, and a second black can on a block lies in its shadow. A cable runs from each "
       "can to a box labelled logger. Parallel rays come down from the upper left at 45 degrees.")


@figure("b2-02-lab-kit", size=(5.0, 2.2), aspect="equal", alt=ALT)
def lab_kit(c):
    c.segment((-2, 0), (112, 0), color="ink", width=0.8)
    # the ruler and its shadow
    c.region([(RULER_X - 0.6, 0), (RULER_X, 0), (RULER_X, RULER_H), (RULER_X - 0.6, RULER_H)], color="ink", k=0.5,
             edge="ink", width=0.4)
    c.segment((RULER_X, 0), (RULER_X + SHADOW, 0), color="ink", width=2.2)
    c.segment((RULER_X - 14, RULER_H + 14), (RULER_X + SHADOW, 0), color="series2", width=0.6, dash="dashed")
    c.arc((RULER_X + SHADOW, 0), 6, 180 - E, 180, color="ink", width=0.5)
    c.label((RULER_X + SHADOW - 7.6, 2.6), "e", pos="center")
    c.text((RULER_X - 1.6, RULER_H - 4), "ruler, 30 cm", pos="left")
    c.text((RULER_X + SHADOW / 2, 0), "shadow", pos="below")
    # the two blocks and the cans
    for x, k in ((SUN_X, 0.8), (SHADE_X, 0.8)):
        c.region([(x - FOAM_W / 2, 0), (x + FOAM_W / 2, 0), (x + FOAM_W / 2, FOAM_H), (x - FOAM_W / 2, FOAM_H)],
                 color="ink", k=k, edge="ink", width=0.4)
        c.circle((x, FOAM_H + R_CAN), R_CAN, color="ink", width=0.6, fill="ink")
        c.path([(x, FOAM_H + 2 * R_CAN), (x + 1.5, FOAM_H + 2 * R_CAN + 4), (x + 8, FOAM_H + 2 * R_CAN + 6)],
               color="muted", width=0.6)
    c.text((SUN_X, 0), "can in the sun", pos="below")
    c.text((SHADE_X, 0), "can in the shade", pos="below")
    c.text((SUN_X + FOAM_W / 2 + 1, FOAM_H / 2), "foam", pos="right")
    # the card and the edge of its shadow
    c.region([(CARD_X - 0.5, 0), (CARD_X, 0), (CARD_X, CARD_H), (CARD_X - 0.5, CARD_H)], color="ink", k=0.3,
             edge="ink", width=0.4)
    c.text((CARD_X - 1, CARD_H - 2), "card", pos="left")
    c.segment((CARD_X - 8, CARD_H + 8), (CARD_X + CARD_H / SLOPE, 0), color="series2", width=0.6, dash="dashed")
    # the logger
    c.rounded_rect(104, 13, 112, 18, 0.6, color="ink", width=0.5)
    c.text((108, 18), "logger", pos="above")
    c.path([(SUN_X + 8, FOAM_H + 2 * R_CAN + 6), (70, 21), (104, 16.5)], color="muted", width=0.6)
    c.path([(SHADE_X + 8, FOAM_H + 2 * R_CAN + 6), (104, 14.5)], color="muted", width=0.6)
    # the sunlight
    for x0 in (22.0, 34.0, 46.0):
        c.arrow((x0, 40), (x0 + 12, 28), color="series2", width=0.8)
    c.text((22, 40), "sunlight", pos="above left")
