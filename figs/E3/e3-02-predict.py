"""E3, Chapter 2, fig:rfr-predict. The coin in the empty mug (index.md and ex:rfr-coin), drawn to scale in cm.

The mug is 8.0 cm deep and 8.0 cm wide inside. The coin is 1.8 cm across, its centre 6.0 cm from the near wall, so
it reaches from 5.1 to 6.9 cm. The line of sight at 45 degrees past the near rim meets the bottom at the far corner,
8.0 cm from the near wall, beyond the coin (asserted), so the coin is hidden.
"""

import math

from phb.figlib import figure, style

from _e3_02 import W

DEPTH, WIDTH, COIN, CENTRE, LOOK = 8.0, 8.0, 1.8, 6.0, 45.0
C0, C1 = CENTRE - COIN / 2, CENTRE + COIN / 2
HIT = DEPTH * math.tan(math.radians(LOOK))
assert round(C0, 1) == 5.1 and round(C1, 1) == 6.9 and HIT > C1 and round(HIT, 1) == 8.0

ALT = ("A mug drawn in cross-section, 8 centimetres deep and 8 centimetres wide inside, with a coin on its bottom "
       "towards the far wall. An eye at the upper left looks down past the near rim at 45 degrees. The line of sight "
       "reaches the bottom only at the far corner, so the near wall hides the coin.")


@figure("e3-02-predict", size=(W(0.7), 2.5), alt=ALT)
def predict(c):
    c.view(-5.5, 10.5, -1.6, 12.6)
    t = 0.35
    c.polygon([(-t, DEPTH), (-t, -t), (WIDTH + t, -t), (WIDTH + t, DEPTH), (WIDTH, DEPTH), (WIDTH, 0.0), (0.0, 0.0),
               (0.0, DEPTH)], fill="light", color="ink", width=style.VECTOR)
    c.polygon([(C0, 0.0), (C1, 0.0), (C1, 0.3), (C0, 0.3)], fill="accent", color="ink", width=style.CTRL)
    eye = (-4.0, DEPTH + 4.0 * math.tan(math.radians(90 - LOOK)))
    c.segment(eye, (HIT, 0.0), color="accent", width=style.VECTOR, dash="dashed")
    c.circle(eye, 0.45, color="ink", fill="white")
    c.text((eye[0], eye[1] + 0.45), "eye", pos="above")
    c.text((C0 - 0.1, 0.65), "coin", pos="left")
    c.label((WIDTH + t, DEPTH / 2), f"{DEPTH:.1f}\\ \\mathrm{{cm}}", pos="right")
    c.label((WIDTH / 2, -t), f"{WIDTH:.1f}\\ \\mathrm{{cm}}", pos="below")
    c.segment((0.0, DEPTH), (0.0, DEPTH + 2.4), color="muted", width=style.CONSTR, dash="dotted")
    c.angle((0.0, DEPTH), (0.0, DEPTH + 2.0), eye, None, r=30)
    c.label((-1.3, DEPTH + 3.15), f"{LOOK:.0f}^\\circ", pos="center")
