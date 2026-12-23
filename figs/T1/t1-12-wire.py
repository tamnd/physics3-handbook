"""T1, Chapter 12, fig:phs-wire. A wire through a block of ice, not to scale.

(a) The block seen along its length: it rests on a post (the one in front; another stands at the far end). A thin
wire lies across the top, has cut part of the way down, and hangs down both sides with a weight at each end. The
track above the wire has frozen again (dotted). (b) A section across the wire: the ice melts in a thin film under
it, the water flows around it (arrows) and freezes again above it, and the latent heat of the freezing passes down
through the wire. The numbers of sec:phs-ice: 2 x 5 kg on a wire 0.5 mm thick over a block 5 cm wide give 98.1 N on
25 mm^2, 3.9 MPa, and lower the melting point by 0.29 K: asserted.
"""

import math

from _t1_12 import WATER

from phb.figlib import FULL, figure, style, tint

F = 2 * 5 * 9.81
P = F / (0.5e-3 * 0.05)
assert round(F, 1) == 98.1 and round(P / 1e6, 1) == 3.9
assert round(P / 13.465e6, 2) == 0.29
ICE = tint("series1", 0.9)
WOOD = tint("muted", 0.7)
METAL = tint("muted", 0.45)

ALT = ("Two drawings, not to scale. (a) A block of ice seen end on rests on a post that stands on a table. A thin "
       "wire runs across the block about a third of the way down from its top, and hangs down both sides of "
       "the block, with a weight of 5 kilograms at each end. A dotted line above the wire marks the track that "
       "has frozen again. (b) A close view of a section across the wire, a small circle in the ice. Under it a "
       "thin film of water is marked melts; curved arrows carry the water around both sides of the wire to "
       "the top, marked freezes. A red arrow of heat points down through the wire, from the top to the bottom.")


def weight(c, x, y):
    """A weight of 5 kg hanging from its hook at (x, y)."""
    c.path([(x, y), (x, y - 0.12)], color="ink", width=style.CTRL)
    c.polygon([(x - 0.17, y - 0.12), (x + 0.17, y - 0.12), (x + 0.21, y - 0.55), (x - 0.21, y - 0.55)],
              fill=METAL, color="ink", width=style.VECTOR)
    c.label((x, y - 0.34), r"5\,\mathrm{kg}", pos="center", size="footnotesize")


@figure("t1-12-wire", size=(FULL, 2.4), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def wire(a, b):
    x0, x1, y0, y1 = -0.75, 0.75, 1.4, 2.4      # the block
    cut = y1 - 0.33                             # the wire inside it
    a.path([(-1.6, 0.0), (1.6, 0.0)], color="ink", width=style.VECTOR)
    a.polygon([(-0.3, 0.0), (0.3, 0.0), (0.3, y0), (-0.3, y0)], fill=WOOD, color="ink", width=style.VECTOR)
    a.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=ICE, color="ink", width=style.VECTOR)
    a.path([(0.0, y1), (0.0, cut + 0.04)], color="series1", width=style.CTRL, dash="dotted")
    a.path([(x0 - 0.04, 0.95), (x0 - 0.04, cut), (x1 + 0.04, cut), (x1 + 0.04, 0.95)], color="ink",
           width=style.VECTOR)
    weight(a, x0 - 0.04, 0.95)
    weight(a, x1 + 0.04, 0.95)
    a.text((0.0, y1), "ice at 0 °C", pos="above", gap=3)
    a.text((x1 + 0.04, cut), "wire", pos="right", gap=3)
    a.text((0.0, 0.7), "post", pos="center")
    a.caption = "the set-up"
    r = 0.32
    b.polygon([(-1.3, -1.2), (1.3, -1.2), (1.3, 1.3), (-1.3, 1.3)], fill=ICE, color="ink", width=style.CTRL)
    film = [(r * 1.18 * math.cos(t), r * 1.18 * math.sin(t) - 0.04) for t in
            [math.radians(a_) for a_ in range(180, 361, 10)]]
    film += [(r * math.cos(t), r * math.sin(t)) for t in [math.radians(a_) for a_ in range(360, 179, -10)]]
    b.polygon(film, fill=WATER, color=WATER, width=style.CTRL)
    b.circle((0, 0), r, fill=METAL, color="ink", width=style.VECTOR)
    for s in (-1, 1):
        pts = [(s * 0.5 * math.cos(math.radians(t)), 0.5 * math.sin(math.radians(t))) for t in range(-60, 61, 10)]
        b.path(pts, color="series1", width=style.VECTOR, arrow="->", smooth=True)
    b.arrow((0.0, 0.85), (0.0, -0.85), color="series5", width=1.2)
    b.text((0.12, 0.75), "heat", pos="right", gap=2)
    b.text((-0.3, -0.5), "melts", pos="below left", gap=2)
    b.text((-0.25, 0.45), "freezes", pos="above left", gap=2)
    b.caption = "around the wire"
