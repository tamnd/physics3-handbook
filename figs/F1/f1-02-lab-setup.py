"""F1, Chapter 2, fig:oom-lab-setup. The kit of lab:oom-pinhole-sun. (a) Rays from the two edges of the Sun cross at a
pinhole in foil over a hole in a card and make an image of diameter d on a second card at the distance L; the two
shaded triangles are similar, with the angles not to scale. (b) The observer stands with the back to the Sun and
looks only at the image on the card.
"""

import math

from phb.figlib import FULL, figure, style, tint

D, R, L = 1.3, 3.2, 1.4            # the drawing: the Sun, its distance and the card distance, not to scale
d = D * L / R

ALT = ("Two panels. Panel a: on the left, a large circle marked Sun, with its diameter marked D. Two rays leave the "
       "top and bottom edges of the Sun, cross at a small gap marked pinhole in a vertical card, and land on a second "
       "card on the right, where the image is marked d. The distance from the Sun to the pinhole is marked r, and "
       "the distance from the pinhole to the second card is marked L. The triangle between the Sun and the pinhole "
       "and the triangle between the pinhole and the image are shaded. Panel b: the Sun at the top left with rays; "
       "a person stands with the back to the Sun and holds a card with a pinhole; light through the pinhole falls on "
       "a second card held lower and in front of the person, where a small bright disc is marked image. The words "
       "back to the Sun are next to the person.")


@figure("f1-02-lab-setup", size=(FULL, 2.4), panels=2, share=False, ratios=(1.5, 1), alt=ALT)
def lab_setup(a, b):
    top, bot, pin, img_t, img_b = (0, D / 2), (0, -D / 2), (R, 0), (R + L, -d / 2), (R + L, d / 2)
    a.circle((-0.15, 0), D / 2 + 0.02, color="accent", width=0.7, fill=tint("accent", 0.8))
    a.text((-0.15, D / 2 + 0.08), "Sun", pos="above")
    a.region([top, bot, pin], color="accent", k=0.85)
    a.region([pin, img_t, img_b], color="accent", k=0.7)
    a.path([top, img_t], color="accent", width=0.8)
    a.path([bot, img_b], color="accent", width=0.8)
    a.path([(R, 0.06), (R, 0.75)], color="ink", width=2.0)
    a.path([(R, -0.06), (R, -0.75)], color="ink", width=2.0)
    a.text((R, 0.78), "pinhole", pos="above")
    a.path([(R + L, -0.7), (R + L, 0.7)], color="ink", width=2.0)
    a.text((R + L, 0.73), "card", pos="above")
    a.arrow((0.0, D / 2), (0.0, -D / 2), both=True, width=0.6)
    a.label((0.06, 0.0), "D", pos="right", gap=1)
    a.arrow((R + L + 0.14, d / 2), (R + L + 0.14, -d / 2), both=True, width=0.6)
    a.label((R + L + 0.17, 0), "d", pos="right", gap=1)
    a.arrow((0.0, -0.95), (R, -0.95), both=True, width=0.6)
    a.label((R / 2, -0.95), "r", pos="below")
    a.arrow((R, -0.95), (R + L, -0.95), both=True, width=0.6)
    a.label((R + L / 2, -0.95), "L", pos="below")
    a.caption = "similar triangles"
    # (b) the observer, in metres
    b.circle((0.15, 2.35), 0.2, color="accent", width=0.7, fill=tint("accent", 0.8))
    for t in range(0, 360, 45):
        u = math.radians(t)
        b.path([(0.15 + 0.27 * math.cos(u), 2.35 + 0.27 * math.sin(u)),
                (0.15 + 0.36 * math.cos(u), 2.35 + 0.36 * math.sin(u))], color="accent", width=0.5)
    b.path([(-0.2, 0), (2.4, 0)], color="ink", width=style.AXIS)
    x0 = 1.0
    b.circle((x0, 1.62), 0.12, color="ink", width=0.8)
    b.path([(x0, 1.5), (x0, 0.85)], color="ink", width=0.9)
    b.path([(x0 - 0.18, 0), (x0, 0.85), (x0 + 0.18, 0)], color="ink", width=0.9)
    b.path([(x0, 1.35), (x0 + 0.28, 1.3), (x0 + 0.4, 1.42)], color="ink", width=0.9)
    b.path([(x0, 1.3), (x0 + 0.42, 1.0), (x0 + 0.75, 0.82)], color="ink", width=0.9)
    b.path([(x0 + 0.4, 1.3), (x0 + 0.4, 1.56)], color="ink", width=2.0)
    b.path([(x0 + 0.75, 0.7), (x0 + 0.75, 0.95)], color="ink", width=2.0)
    b.path([(0.4, 2.15), (x0 + 0.4, 1.43), (x0 + 0.75, 0.83)], color="accent", width=0.6, dash="dashed")
    b.point((x0 + 0.75, 0.83), color="accent", r=2.2)
    b.text((x0 + 0.8, 0.83), "image", pos="right")
    b.text((x0 + 0.1, 1.95), "back to the Sun", pos="right")
    b.caption = "the observer"
