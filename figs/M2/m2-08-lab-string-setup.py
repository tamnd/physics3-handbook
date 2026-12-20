"""M2, Chapter 8, fig:stw-lab-string-setup. Part one of lab:stw-string-tube from the side, to scale, in metres. The
table top is y = 0, from its near end x = -0.03 to its far edge x = 0.666. A pencil clamped upright against the
near end (centre x = -0.034) holds the knot at y = 0.08. The speaker (10 cm by 5 cm) lies on its back 5 cm from the
pencil, with a cotton bud 3 cm tall on its cone and the paper clip loop on the bud at (0.066, 0.08). The cord runs
straight through the loop to the second pencil, taped on the top edge of a stack of books 7.2 cm high at the edge of
the table, so L = 0.600 m (_m2_08_lab), and hangs down to the bottle of 1 L (8 cm across). The cord is drawn in
its mode n = 3 at its two extreme positions, with an amplitude of 1.5 mm drawn ten times larger."""

import numpy as np
from _m2_08 import node
from _m2_08_lab import L

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

X_P1 = -0.034                        # the upright pencil
X_SPK = X_P1 + 0.004 + 0.05          # the near side of the speaker, 5 cm from the pencil
X_LOOP, Y_CORD = X_SPK + 0.05, 0.08
X_PEN = X_LOOP + L
AMP = 10 * 1.5e-3
BOOKS = ((X_PEN - 0.20, 0.026), (X_PEN - 0.19, 0.024), (X_PEN - 0.195, 0.022))
assert abs(sum(h for _, h in BOOKS) + 0.008 - Y_CORD) < 1e-12

ALT = ("A side view, to scale, of the cord on a table. At the left a pencil stands upright in a clamp at the end of "
       "the table, and the cord is tied to it 8 centimetres above the table. The cord runs to the right, through a "
       "small loop on a cotton bud that stands on the cone of a speaker lying on its back, and on over a pencil on "
       "top of a stack of books at the right edge of the table. From there it hangs down to a bottle of water. "
       "Between the loop and the pencil on the books the cord is drawn swinging in three loops, with two nodes "
       "between the ends. The distance L from the loop to the pencil is 0.6 metres.")


def tag(c, p, q, word):
    """A word below the table at q with a thin leader line up to the part at p."""
    c.segment(p, q, color="mutedtext", width=style.CONSTR)
    c.text(q, word, pos="below", size="small", gap=2)


@figure("m2-08-lab-string-setup", size=(FULL, 2.5), alt=ALT)
def lab_string_setup(c):
    # table, upright pencil and clamp
    c.path([(-0.03, 0), (X_PEN, 0), (X_PEN, -0.03), (-0.03, -0.03)], color="ink", width=style.CTRL, closed=True,
           fill=tint("muted", 0.75))
    c.path([(X_P1 - 0.004, -0.06), (X_P1 + 0.004, -0.06), (X_P1 + 0.004, 0.17), (X_P1, 0.18), (X_P1 - 0.004, 0.17)],
           color="ink", width=style.CTRL, closed=True, fill=tint("series2", 0.6))
    c.path([(0.0, 0.012), (X_P1 - 0.014, 0.012), (X_P1 - 0.014, -0.042), (0.0, -0.042)], color="ink",
           width=style.CURVE * 1.6)
    c.text((X_P1, 0.18), "pencil", pos="above", size="small", gap=3)
    c.text((X_P1 - 0.014, -0.015), "clamp", pos="left", size="small", gap=3)
    # speaker on its back, bud and loop
    c.path([(X_SPK, 0), (X_SPK + 0.10, 0), (X_SPK + 0.10, 0.05), (X_SPK, 0.05)], color="ink", width=style.CTRL,
           closed=True, fill=tint("muted", 0.55))
    c.path([(X_LOOP - 0.03, 0.05), (X_LOOP - 0.015, 0.042), (X_LOOP + 0.015, 0.042), (X_LOOP + 0.03, 0.05)],
           color="ink", width=style.CTRL)
    c.segment((X_LOOP, 0.042), (X_LOOP, Y_CORD - 0.004), color="ink", width=style.CTRL)
    c.circle((X_LOOP, Y_CORD), 0.004, color="ink", width=style.CTRL)
    tag(c, (X_SPK + 0.08, 0.01), (X_SPK + 0.12, -0.06), "speaker")
    tag(c, (X_LOOP + 0.003, Y_CORD - 0.012), (X_LOOP + 0.1, 0.03), "loop")
    # books and the second pencil
    y0 = 0.0
    for x0, h in BOOKS:
        c.path([(x0, y0), (X_PEN, y0), (X_PEN, y0 + h), (x0, y0 + h)], color="ink", width=style.CTRL, closed=True,
               fill=tint("series1", 0.7))
        y0 += h
    c.circle((X_PEN, y0 + 0.004), 0.004, color="ink", width=style.CTRL, fill=tint("series2", 0.6))
    tag(c, (X_PEN - 0.12, 0.01), (X_PEN - 0.12, -0.06), "books")
    c.text((0.30, -0.06), "table", pos="below", size="small", gap=2)
    # the cord: knot to loop, the mode n = 3 from the loop to the pencil, then down to the bottle
    c.segment((X_P1 + 0.004, Y_CORD), (X_LOOP, Y_CORD), color="ink", width=style.CTRL)
    xs = np.linspace(0, 1, 301)
    y3 = AMP * np.sin(3 * np.pi * xs)
    c.path(np.stack([X_LOOP + L * xs, Y_CORD - y3], axis=1), color="muted", width=style.CTRL)
    c.path(np.stack([X_LOOP + L * xs, Y_CORD + y3], axis=1), color="ink", width=style.CURVE)
    for j in (1, 2):
        node(c, (X_LOOP + L * j / 3, Y_CORD))
    xh = X_PEN + 0.008
    c.path([(X_PEN + 0.002, Y_CORD), (xh, Y_CORD - 0.006), (xh, -0.10)], color="ink", width=style.CTRL)
    c.text((X_LOOP + L / 2, Y_CORD + AMP + 0.004), "cord", pos="above", size="small", gap=2)
    # the bottle of 1 L, 8 cm across
    c.path([(xh - 0.012, -0.10), (xh + 0.012, -0.10), (xh + 0.012, -0.13), (xh + 0.04, -0.16), (xh + 0.04, -0.33),
            (xh - 0.04, -0.33), (xh - 0.04, -0.16), (xh - 0.012, -0.13)], color="ink", width=style.CTRL,
           closed=True, fill=tint("series1", 0.55))
    c.text((xh + 0.04, -0.24), "bottle", pos="right", size="small", gap=3)
    ph.dimension(c, (X_LOOP, 0.14), (X_PEN, 0.14), label="L")
