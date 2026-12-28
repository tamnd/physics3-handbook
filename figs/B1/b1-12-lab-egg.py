"""B1, Chapter 12, fig:saf-lab-egg, Section 6 (the egg lab). (a) The set-up of lab:saf-egg-drop, not to scale: an egg
in a sealed bag above the pad of two paper tubes on the floor, the drop height h from the top of the pad to the egg, a
ruler upright behind the pad and a phone on a pile of books level with it. (b) The three soft landings to scale, in
millimetres: a strip of printer paper folded into a zigzag of nine faces 13 mm high between two squares of card, two
tubes of newsprint 50 mm across and 50 mm tall between two pieces of card, and a cushion 100 mm thick."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ZIG, TUBE, CUSHION = 13.0, 50.0, 100.0  # mm, the heights of the three landings
TUBE_D = 50.0  # mm, the width of each paper tube
assert ZIG < TUBE < CUSHION

ALT = ("Two drawings. Left: an egg inside a bag hangs above a pad of two upright tubes that stands on the floor. A "
       "dimension line labelled h runs from the top of the pad to the bottom of the egg. An upright ruler stands "
       "just behind the pad, and a phone stands on a pile of books to the left, level with the pad. Right: three "
       "landings side by side, to scale. A low zigzag between two thin plates, 13 mm high, labelled zigzag; two tubes "
       "50 mm wide side by side between two thin plates, 50 mm high, labelled tubes; and a tall shaded block 100 mm "
       "high, labelled cushion.")


def egg(c, cx, cy, a=2.0, b=2.8):
    """An egg lying on its side, as an ellipse, in a bag drawn as a dashed outline."""
    pts = [(cx + b * math.cos(t), cy + a * math.sin(t)) for t in [2 * math.pi * k / 72 for k in range(72)]]
    c.polygon(pts, color="ink", width=0.9, fill="white")
    bag = [(cx - b - 0.8, cy - a - 0.6), (cx + b + 0.8, cy - a - 0.6), (cx + b + 0.8, cy + a + 2.6),
           (cx - b - 0.8, cy + a + 2.6)]
    c.path(bag, color="muted", width=0.6, dash="dashed", closed=True)


def plates(c, x0, w, h, plate):
    """The two pieces of card, below and on top of a pad."""
    c.region([(x0, 0), (x0 + w, 0), (x0 + w, plate), (x0, plate)], color="ink", k=0.5)
    c.region([(x0, h - plate), (x0 + w, h - plate), (x0 + w, h), (x0, h)], color="ink", k=0.5)


def tube_pad(c, x0, w, h, plate, d):
    """Two paper tubes of width d side by side, seen from the side, between two pieces of card of width w."""
    plates(c, x0, w, h, plate)
    left = x0 + (w - 2 * d) / 2
    for k in range(2):
        x = left + k * d
        c.polygon([(x, plate), (x + d, plate), (x + d, h - plate), (x, h - plate)], color="accent", width=0.8,
                  fill="white")


def zigzag(c, x0, w, h, plate, faces):
    """A strip of paper folded into a zigzag of the given number of faces, between two squares of card."""
    plates(c, x0, w, h, plate)
    step = (w - 4.0) / faces
    pts = [(x0 + 2.0 + step * k, h - plate if k % 2 else plate) for k in range(faces + 1)]
    c.path(pts, color="accent", width=0.9)


@figure("b1-12-lab-egg", size=(4.7, 2.4), panels=2, cols=2, share=False, aspect="equal", alt=ALT)
def lab_egg(a, b):
    # (a) the set-up, in centimetres, not to scale
    ph.ground(a, -16, 14, 0.0)
    tube_pad(a, -3.0, 6.0, 4.0, 0.4, 2.8)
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
    ph.ground(b, -10, 345, 0.0)
    zigzag(b, 0.0, 80.0, ZIG, 1.0, 9)
    b.text((40, ZIG), "13 mm", pos="above")
    b.text((40, ZIG + 22), "zigzag", pos="above")
    tube_pad(b, 100.0, 110.0, TUBE, 1.0, TUBE_D)
    b.text((155, TUBE), "50 mm", pos="above")
    b.text((155, TUBE + 22), "tubes", pos="above")
    b.region([(235, 0), (335, 0), (335, CUSHION), (235, CUSHION)], color="accent", k=0.7, edge="ink", width=0.6)
    b.text((285, CUSHION / 2), "cushion", pos="center")
    b.text((285, CUSHION), "100 mm", pos="above")
    b.caption = "landings to scale"
