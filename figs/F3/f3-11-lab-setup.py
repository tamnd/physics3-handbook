"""F3, Chapter 11, fig:eig-lab-setup. The set-up of @lab:eig-tower, drawn to scale in units of 10 cm.

(a) The tower from the front, in its plane of sway. A heavy book, 20 cm wide and 3 cm thick, lies flat on the table;
the two thin column rulers stand against its two edges, 20 cm apart, with 3 cm of each foot fixed to the book. The
floors, rulers on edge, cross the columns 9, 18 and 27 cm above the top of the book (the top floor at the tips of the
columns, 30 cm long), each with a lump of plasticine. The tower is drawn leaning in the shape of mode 1 (0.445, 0.802,
1), its top 1.6 cm over, larger than in the lab so that it shows. A thread from the top floor runs level to a pencil,
fixed on a stack of books, and down to a bag of water. A sheet of mm paper stands behind (a light grid), and dashed
rest lines give the shifts x1, x2 and x3. (b) Seen from above: the book, the floor on edge between the columns (seen
end on), the mm paper behind and the phone on its stand in front, about 1 m away (drawn nearer), with its field of
view; the double arrow is the sway. Asserted: 3 cm of foot and 27 cm make 30 cm, the length of a ruler; the storeys
are 9 cm, as in _f3_11, where two columns of 0.4 g/cm make 7.2 g a storey.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BOOK_W, BOOK_H, STOREY = 20.0, 3.0, 9.0
S = 0.1                                         # the drawing unit is 10 cm
assert BOOK_H + 3 * STOREY == 30.0 and abs(2 * 0.4 * STOREY - 7.2) < 1e-12
LEAN = 1.6 * np.array([0.445, 0.802, 1.0])     # a drawn sway in cm, the shape of mode 1
YS = [BOOK_H * S] + [(BOOK_H + STOREY * j) * S for j in (1, 2, 3)]
XS = [0.0] + list(LEAN * S)
W = BOOK_W * S

ALT = ("Two drawings. (a) The tower from the front: a book lies flat on a table; two thin upright rulers stand "
       "against its left and right edges, 20 centimetres apart, and lean a little to the right. Three rulers on "
       "edge cross them as floors, 9, 18 and 27 centimetres above the book, each with a lump of plasticine. A "
       "thread runs from the top floor to the right, over a pencil on a stack of books, and down to a hanging bag. "
       "A grid of mm paper is behind the tower, and the shifts x1, x2 and x3 of the floors are marked. (b) The "
       "same from above: the book, the two columns seen end on, a floor between them, the mm paper behind, and in "
       "front a phone on a stand whose view takes in the whole tower; a double arrow shows the sway, across the "
       "line of sight.")


@figure("f3-11-lab-setup", size=(FULL, 3.0), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def lab_setup(a, b):
    for gx in np.arange(-0.4, 2.61, 0.2):
        a.path([(gx, 0.5), (gx, 3.3)], color="light", width=style.GRID)
    for gy in np.arange(0.6, 3.31, 0.2):
        a.path([(-0.4, gy), (2.6, gy)], color="light", width=style.GRID)
    ph.ground(a, -0.6, 3.9, 0.0)
    a.polygon([(0, 0), (W, 0), (W, YS[0]), (0, YS[0])], fill=tint("muted", 0.7), color="ink", width=style.CTRL)
    a.text((W / 2, YS[0] / 2), "book", size="footnotesize")
    for x0 in (0.0, W):
        a.path([(x0, 0.0), (x0, YS[0])] + [(x0 + XS[j], YS[j]) for j in range(1, 4)], color="ink",
               width=style.VECTOR)
    for j in range(1, 4):
        y, dx = YS[j], XS[j]
        a.polygon([(-0.15 + dx, y - 0.05), (W + 0.15 + dx, y - 0.05), (W + 0.15 + dx, y + 0.05),
                   (-0.15 + dx, y + 0.05)], fill=tint("muted", 0.5), color="ink", width=style.CTRL)
        cx = W / 2 + dx
        a.polygon([(cx - 0.3, y + 0.05), (cx + 0.3, y + 0.05), (cx + 0.24, y + 0.3), (cx - 0.24, y + 0.3)],
                  fill=tint("accent", 0.6), color="accent", width=style.CTRL)
        a.path([(-0.15, y - 0.3), (-0.15, y + 0.1)], color="muted", width=style.CONSTR, dash="dashed")
        a.arrow((-0.15, y - 0.2), (-0.15 + dx, y - 0.2), color="accent", width=style.CTRL)
        a.label((-0.15, y - 0.2), f"x_{j}", pos="left", gap=2, color="accent")
    a.text((W / 2 + XS[1] + 0.35, YS[1] + 0.42), "plasticine", pos="right", size="footnotesize")
    yt = YS[3]
    px = 3.35
    a.polygon([(3.1, 0), (3.6, 0), (3.6, yt - 0.07), (3.1, yt - 0.07)], fill=tint("muted", 0.8), color="ink",
              width=style.CTRL)
    a.text((3.35, 0.6), "books", size="footnotesize")
    a.path([(W + 0.15 + XS[3], yt + 0.04), (px, yt + 0.04)], color="ink", width=style.CTRL)
    a.arc((px, yt - 0.02), 0.06, 0, 90, color="ink", width=style.CTRL)
    a.circle((px, yt - 0.02), 0.05, color="ink", fill="white", width=style.CTRL)
    a.path([(px + 0.06, yt - 0.02), (px + 0.06, yt - 0.9)], color="ink", width=style.CTRL)
    a.polygon([(px - 0.12, yt - 0.9), (px + 0.24, yt - 0.9), (px + 0.28, yt - 1.35), (px - 0.16, yt - 1.35)],
              fill=tint("muted", 0.55), color="ink", width=style.CTRL)
    a.text((px + 0.06, yt - 1.35), "bag", pos="below", gap=2, size="footnotesize")
    a.text((px, yt + 0.04), "pencil", pos="above", gap=3, size="footnotesize")
    a.text((-0.4, 3.3), "mm paper", pos="above right", gap=2, size="footnotesize", color="mutedtext")
    ph.dimension(a, (W + 0.5, YS[0]), (W + 0.5, YS[1]), "9\\ \\mathrm{cm}")
    a.caption = "the tower from the front"

    b.polygon([(0, 0), (W, 0), (W, 1.4), (0, 1.4)], fill=tint("muted", 0.7), color="ink", width=style.CTRL)
    b.text((W / 2, 1.1), "book", size="footnotesize")
    for x0 in (-0.02, W + 0.02):
        b.polygon([(x0 - 0.02, 0.45), (x0 + 0.02, 0.45), (x0 + 0.02, 0.95), (x0 - 0.02, 0.95)], fill="ink",
                  color="ink", width=style.CTRL)
    b.polygon([(-0.15, 0.68), (W + 0.15, 0.68), (W + 0.15, 0.72), (-0.15, 0.72)], fill=tint("muted", 0.4),
              color="ink", width=style.CTRL)
    b.text((W / 2, 0.55), "floor", size="footnotesize")
    b.path([(-0.5, 1.7), (W + 0.5, 1.7)], color="muted", width=style.VECTOR)
    b.text((W / 2, 1.7), "mm paper", pos="above", gap=2, size="footnotesize", color="mutedtext")
    b.polygon([(0.85, -1.3), (1.15, -1.3), (1.15, -1.22), (0.85, -1.22)], fill="ink", color="ink", width=style.CTRL)
    b.text((W / 2, -1.3), "phone", pos="below", gap=2, size="footnotesize")
    b.path([(1.0, -1.22), (-0.45, 1.65)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([(1.0, -1.22), (2.45, 1.65)], color="muted", width=style.CONSTR, dash="dashed")
    b.arrow((0.55, -0.35), (1.45, -0.35), color="accent", width=style.VECTOR, both=True)
    b.text((W / 2, -0.35), "sway", pos="below", gap=3, color="accent", size="footnotesize")
    b.caption = "from above"
