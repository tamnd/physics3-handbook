"""S14, Chapter 10, fig:frc-rest-fbd (sec:frc-on-a-slope). The book of 2.0 kg at rest on the board 1.0 m long and
0.60 m high (BOOK_* of _s14_10a.py, made up). (a) The book on the board with its three forces from the body, to one
scale: the weight 19.62 N, the normal force of the board 15.70 N and the friction of the board 11.77 N up the slope.
(b) The free-body diagram on a dot, to a larger scale: the weight with its two parts (dashed lines), and the normal
force and the friction, each as long as the part it balances.
"""

import numpy as np

from _s14_10a import BOOK_FG, BOOK_H, BOOK_L, BOOK_PAR, BOOK_PERP, board, book_on, slope_forces

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.011                     # (a): units of the drawing for each newton
K2 = 0.03                     # (b)

ALT = ("Two panels. (a) A book lies at rest on a board that rises to the right and rests on a block. Three arrows "
       "start on the book: the weight, straight down from its middle; the normal force of the board, from the "
       "middle of its base, at right angles to the board and away from it; and the friction of the board, along "
       "the board and up the slope. (b) A dot with the same forces. The weight is split into two dashed parts: "
       "F parallel down the slope and F perp into the board. The normal force F N is as long as F perp and points "
       "the other way, and the friction F f s is as long as F parallel and points the other way.")


@figure("s14-10-rest-fbd", size=(5.3, 2.2), panels=2, ratios=(1.3, 1.0), alt=ALT)
def rest_fbd(a, b):
    a.caption = "the book on the board"
    s = board(a, -0.5, BOOK_L, BOOK_H, ground=(0.15, 0.2), prop_at=0.05)
    bk = book_on(a, s, 0.27 * BOOK_L)
    tw, tn, tf = slope_forces(a, bk, s, K, BOOK_FG, BOOK_PERP, BOOK_PAR, gap=0.015)
    a.text(tuple(bk.center + (0.0, -0.55 * K * BOOK_FG)), "weight", pos="right", gap=3, color="series1")
    a.text(tuple(tn), "normal force of the board", pos="left", gap=3, color="series3")
    a.text(tuple(tf), "friction of the board", pos="above left", gap=3, color="series2")

    b.caption = "the free-body diagram"
    p = np.array([0.0, 0.0])
    u, n = s.u, s.n
    ph.force(b, p, (0.0, -K2 * BOOK_FG), kind="weight")
    ph.components(b, p, (0.0, -K2 * BOOK_FG), labels=(r"F_\parallel", r"F_\perp"), axis=s.tilt, color="series1",
                  pos=("left", "right"))
    tn = ph.force(b, p, K2 * BOOK_PERP * n, kind="normal")
    tf = ph.force(b, p, K2 * BOOK_PAR * u, kind="friction")
    b.point(tuple(p), r=1.8)
    b.label(tuple(p + (0.0, -K2 * BOOK_FG)), "F_g", pos="below", gap=3, color="series1")
    b.label(tuple(tn), "F_N", pos="above left", gap=2, color="series3")
    b.label(tuple(tf), "F_{f,s}", pos="above right", gap=2, color="series2")
