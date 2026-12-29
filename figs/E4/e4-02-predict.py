"""E4, Chapter 2, fig:mpl-predict. The pair of disc magnets from above, and the phone 15 cm from the middle.

Lengths in centimetres, to scale. The discs are 1.0 cm across; the left one shows its north pole, the right one its
south pole. (a) Their centres are s = 1 cm apart, so the edges touch. (b) A strip of card 1 cm wide sits between the
edges, so the centres are s = 2 cm apart. The phone, 7 cm by 15 cm, lies with its long side on the line through the
centres; its sensor (the dot) is 15 cm from the middle of the pair, 1 cm in from the near end of the phone. The
picture asks a question, so it shows no field. (The answer, from the exact sum of the two dipole fields: 1.45 uT for
s = 1 cm and 2.93 uT for s = 2 cm, about twice.)
"""

from _e4_02 import pair
from phb.figlib import WIDE, figure, style, tint

X = 15.0
assert abs(pair(0.15, 0.01) * 1e6 - 1.45) < 0.01 and abs(pair(0.15, 0.02) * 1e6 - 2.93) < 0.01


def draw(c, s):
    c.view(-2.5, 20.5, -3.75, 3.75)
    c.line((-3, 0), (21, 0), color="muted", width=style.CONSTR)
    if s > 1.0:
        c.polygon([(-0.5, -1.4), (0.5, -1.4), (0.5, 1.4), (-0.5, 1.4)], fill=tint("muted", 0.85), color="muted",
                  width=style.CONSTR)
    for x, name, k in ((-s / 2, "N", 0.55), (s / 2, "S", 0.85)):
        c.circle((x, 0), 0.5, color="ink", width=style.VECTOR, fill=tint("ink", k))
        c.label((x, 0.5), name, pos="above", math=False, size="footnotesize")
    # the phone: its near end 1 cm before the sensor, 7 cm wide
    x0 = X - 1.0
    c.rounded_rect(x0, -3.5, x0 + 15.0, 3.5, 0.9, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.point((X, 0), color="accent", r=2.0)
    c.arrow((0, -2.6), (X, -2.6), color="ink", width=style.CTRL, both=True)
    c.segment((0, -0.7), (0, -2.9), color="muted", width=style.CONSTR)
    c.text((X / 2, -2.6), "15 cm", pos="above", size="footnotesize")
    c.text((x0 + 1.5, 2.0), "phone", pos="right", size="footnotesize")


ALT = ("Two views from above, one over the other. In each, two small discs sit on a line on the left, the left one "
       "marked N and the right one marked S, and a large rounded phone lies on the same line on the right, cut by "
       "the edge of the picture, with a dot for its sensor 15 centimetres from the middle of the discs. (a) The "
       "discs touch, their centres 1 centimetre apart. (b) A strip of card sits between them, and their centres are "
       "2 centimetres apart.")


@figure("e4-02-predict", size=(WIDE, 3.1), panels=2, cols=1, alt=ALT)
def predict(a, b):
    draw(a, 1.0)
    a.caption = "centres 1 cm apart"
    draw(b, 2.0)
    b.caption = "centres 2 cm apart, card between"
