"""M1, Chapter 5, fig:cart-lab-setup. The set-up of the lab of the toy cars, from the side."""

from phb.figlib import FULL, figure, style, tint

from _m1_05 import cart, ground

ALT = ("A side view of the lab. A phone on a stand looks straight down on a metre rule that lies on the floor. "
       "Car A rolls to the right toward car B, which stands still. Clay on the front of the cars makes them "
       "stick, and a mark of tape on each car gives the program a point to follow.")


@figure("m1-05-cart-lab-setup", size=(FULL, 2.6), alt=ALT)
def setup(c):
    ground(c, -0.4, 9.4, 0.0)
    # the metre rule, with a mark every 10 cm
    c.polygon([(0.0, 0.0), (8.0, 0.0), (8.0, 0.08), (0.0, 0.08)], color="ink", width=style.CTRL,
              fill=tint("series3", 0.7))
    for i in range(11):
        c.segment((0.8 * i, 0.08), (0.8 * i, 0.2), color="ink", width=style.CTRL)
    c.text((7.9, -0.15), "metre rule", pos="below left")
    # the cars
    cart(c, 1.4, 0.08, w=1.3, h=0.45, color="series1", label="A")
    cart(c, 4.6, 0.08, w=1.3, h=0.45, color="series2", label="B")
    c.rounded_rect(2.7, 0.33, 2.82, 0.6, 0.03, color="muted", fill=tint("muted", 0.5))
    c.rounded_rect(4.48, 0.33, 4.6, 0.6, 0.03, color="muted", fill=tint("muted", 0.5))
    c.text((3.6, 1.0), "clay", pos="above")
    c.segment((3.4, 1.0), (2.85, 0.6), color="muted", width=style.CONSTR)
    c.segment((3.8, 1.0), (4.45, 0.6), color="muted", width=style.CONSTR)
    for x in (2.05, 5.25):
        c.polygon([(x - 0.1, 0.84), (x + 0.1, 0.84), (x + 0.1, 0.9), (x - 0.1, 0.9)], color="ink",
                  fill="ink")
    c.text((5.25, 0.95), "tape mark", pos="above right")
    c.arrow((1.5, 1.25), (2.6, 1.25), color="series1", label="v_0", pos="above")
    # the stand and the phone
    c.segment((4.0, 0.0), (4.0, 4.5), color="muted", width=style.CTRL)
    c.rounded_rect(3.5, 4.5, 4.5, 4.65, 0.04, color="ink", fill=tint("ink", 0.5))
    c.text((4.6, 4.6), "phone, 240 frames/s", pos="right")
    c.segment((3.7, 4.5), (0.3, 0.3), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((4.3, 4.5), (7.7, 0.3), color="muted", width=style.CONSTR, dash="dashed")
