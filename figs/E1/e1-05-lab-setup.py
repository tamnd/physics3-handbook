"""E1, Chapter 5, fig:cap-lab-setup. Left, the lower board from above, 1 unit = 10 cm: the board 25 cm square, the
foil 20.0 cm square in its middle with a tab on the right edge, and four paper spacers 2 cm square at the corners
of the board, outside the foil. Right, the whole set-up from the side, 1 unit = 5 cm, to scale except the gap: the
boards 0.5 cm thick, the spacers and the gap of 2 mm (20 sheets) drawn ten times larger, the book 23 cm wide and
3 cm thick. The tab of the lower foil points right, the tab of the upper foil left; a lead joins each tab to the
multimeter below."""

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two views. Left, from above: a square board with a smaller square of foil in its middle, a tab on the "
       "right edge of the foil, and a small stack of paper at each corner of the board, outside the foil; the foil "
       "is marked 20.0 centimetres on a side. Right, from the side: the lower board with its foil, the paper stacks "
       "at both ends, a gap d, the upper board with its foil underneath, and a book on top. A lead runs from the "
       "tab of each foil to a multimeter below.")

FOIL = tint("muted", 0.55)
WOOD = tint("muted", 0.88)
PAPER = tint("muted", 0.92)


def _rect(c, x0, y0, x1, y1, fill, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=kw.pop("color", "muted"),
              width=kw.pop("width", 0.5), **kw)


@figure("e1-05-lab-setup", size=(FULL, 2.5), alt=ALT)
def lab_setup(c):
    c.view(-0.3, 9.4, -1.75, 2.95)
    # from above, 1 unit = 10 cm
    _rect(c, 0, 0, 2.5, 2.5, WOOD)
    _rect(c, 0.25, 0.25, 2.25, 2.25, FOIL)
    _rect(c, 2.25, 1.15, 2.6, 1.35, FOIL)
    for x, y in ((0.02, 0.02), (2.28, 0.02), (0.02, 2.28), (2.28, 2.28)):
        _rect(c, x, y, x + 0.2, y + 0.2, PAPER)
    ph.dimension(c, (0.25, 0.25), (2.25, 0.25), r"20.0\ \mathrm{cm}", offset=-0.45)
    c.text((1.25, 2.75), "from above", pos="center")
    c.text((1.25, 1.25), "foil", pos="center")
    # from the side, 1 unit = 5 cm; the gap ten times larger
    x0, x1 = 3.6, 8.6
    g = 0.4                                   # the gap of 2 mm, drawn as 2 cm
    _rect(c, x0, 0, x1, 0.1, WOOD)            # lower board
    _rect(c, x0, 0.1 + g, x1, 0.2 + g, WOOD)  # upper board
    c.segment((x0 + 0.5, 0.11), (x1 - 0.5, 0.11), color="ink", width=1.6)
    c.segment((x0 + 0.5, 0.09 + g), (x1 - 0.5, 0.09 + g), color="ink", width=1.6)
    c.segment((x1 - 0.5, 0.11), (x1 + 0.3, 0.11), color="ink", width=1.2)       # tab of the lower foil
    c.segment((x0 + 0.5, 0.09 + g), (x0 - 0.3, 0.09 + g), color="ink", width=1.2)  # tab of the upper foil
    for xs in (x0, x1 - 0.4):
        _rect(c, xs, 0.1, xs + 0.4, 0.1 + g, PAPER)
    _rect(c, x0 + 0.2, 0.2 + g, x1 - 0.2, 0.8 + g, tint("muted", 0.8))
    c.text(((x0 + x1) / 2, 0.5 + g), "book", pos="center")
    ph.dimension(c, (7.5, 0.11), (7.5, 0.09 + g), "d", offset=0.0)
    c.text((6.1, 1.65), "from the side (gap drawn 10 times larger)", pos="center")
    c.arrow((x0 + 1.0, 0.3), (x0 + 0.45, 0.3), color="muted", width=0.5)
    c.text((x0 + 1.0, 0.3), "spacer", pos="right", size="footnotesize")
    # the meter and the leads
    c.rounded_rect(5.2, -1.6, 7.2, -0.75, 0.08, color="ink", width=0.7, fill=tint("muted", 0.9))
    c.text((6.2, -1.17), "multimeter", pos="center", size="footnotesize")
    c.path([(x1 + 0.3, 0.11), (x1 + 0.45, -0.6), (6.95, -0.75)], color="accent", width=0.8, smooth=True)
    c.path([(x0 - 0.3, 0.09 + g), (x0 - 0.5, -0.6), (5.45, -0.75)], color="ink", width=0.8, smooth=True)
