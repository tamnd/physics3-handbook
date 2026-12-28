"""B1, Chapter 12, fig:saf-lab-egg, Section 6 (the egg lab). (a) The set-up of lab:saf-egg-drop, not to scale: an egg
in a sealed bag above a straw pad on the floor, the drop height h from the top of the pad to the egg, a ruler upright
behind the pad and a phone on a pile of books level with it. (b) The three soft landings to scale, in millimetres:
the card pad folded into a zigzag 12 mm high, the straw pad of straws 50 mm long between two squares of card, and a
cushion 100 mm thick."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

CARD, STRAW, CUSHION = 12.0, 50.0, 100.0  # mm, the heights of the three landings
assert CARD < STRAW < CUSHION

ALT = ("Two drawings. Left: an egg inside a bag hangs above a pad of upright straws that stands on the floor. A "
       "dimension line labelled h runs from the top of the pad to the bottom of the egg. An upright ruler stands "
       "just behind the pad, and a phone stands on a pile of books to the left, level with the pad. Right: three "
       "landings side by side, to scale. A low zigzag of card, 12 mm high, labelled card; a pad of straws between two "
       "thin plates 50 mm high, labelled straws; and a tall shaded block 100 mm high, labelled cushion.")


def egg(c, cx, cy, a=2.0, b=2.8):
    """An egg lying on its side, as an ellipse, in a bag drawn as a dashed outline."""
    pts = [(cx + b * math.cos(t), cy + a * math.sin(t)) for t in [2 * math.pi * k / 72 for k in range(72)]]
    c.polygon(pts, color="ink", width=0.9, fill="white")
    bag = [(cx - b - 0.8, cy - a - 0.6), (cx + b + 0.8, cy - a - 0.6), (cx + b + 0.8, cy + a + 2.6),
           (cx - b - 0.8, cy + a + 2.6)]
    c.path(bag, color="muted", width=0.6, dash="dashed", closed=True)


def straw_pad(c, x0, w, h, plate):
    c.region([(x0, 0), (x0 + w, 0), (x0 + w, plate), (x0, plate)], color="ink", k=0.5)
    c.region([(x0, h - plate), (x0 + w, h - plate), (x0 + w, h), (x0, h)], color="ink", k=0.5)
    n = 9
    for k in range(n):
        x = x0 + w * (k + 0.5) / n
        c.segment((x, plate), (x, h - plate), color="accent", width=0.8)


@figure("b1-12-lab-egg", size=(4.7, 2.4), panels=2, cols=2, share=False, aspect="equal", alt=ALT)
def lab_egg(a, b):
    # (a) the set-up, in centimetres, not to scale
    ph.ground(a, -16, 14, 0.0)
    straw_pad(a, -3.0, 6.0, 4.0, 0.4)
    egg(a, 0.0, 20.0)
    ph.dimension(a, (4.6, 4.0), (4.6, 18.0), "h")
    a.polygon([(7.0, 0), (8.2, 0), (8.2, 24.0), (7.0, 24.0)], color="ink", width=0.6, fill="white")
    for k in range(1, 12):
        a.segment((7.0, 2.0 * k), (7.6 if k % 5 else 8.0, 2.0 * k), color="ink", width=0.4)
    a.text((8.4, 23.0), "ruler", pos="right")
    a.polygon([(-15.0, 0), (-9.0, 0), (-9.0, 2.6), (-15.0, 2.6)], color="ink", width=0.6, fill="white")
    a.text((-12.0, 1.3), "books", pos="center")
    a.polygon([(-12.6, 2.6), (-11.4, 2.6), (-11.4, 12.0), (-12.6, 12.0)], color="ink", width=0.8, fill="white")
    a.text((-12.0, 12.0), "phone", pos="above")
    a.caption = "set-up"
    # (b) the three landings to scale, in millimetres
    ph.ground(b, -10, 330, 0.0)
    zig = [(10 + 10 * k, CARD if k % 2 else 0.0) for k in range(9)]
    b.path(zig, color="accent", width=0.9)
    b.text((50, CARD), "12 mm", pos="above")
    b.text((50, CARD + 22), "card", pos="above")
    straw_pad(b, 120.0, 80.0, STRAW, 2.0)
    b.text((160, STRAW), "50 mm", pos="above")
    b.text((160, STRAW + 22), "straws", pos="above")
    b.region([(220, 0), (320, 0), (320, CUSHION), (220, CUSHION)], color="accent", k=0.7, edge="ink", width=0.6)
    b.text((270, CUSHION / 2), "cushion", pos="center")
    b.text((270, CUSHION), "100 mm", pos="above")
    b.caption = "landings to scale"
