"""S14, Chapter 3, fig:acc-ramp-setup. The set-up of the ramp lab, seen from the side (not to scale).

A long board rests with one end on a stack of books and the other end on the floor. Tape marks across the board give
the distances 0.30, 0.60, 0.90, 1.20 and 1.50 m from the start line. A ball waits at the start line, and an open box
at the foot of the board catches it. The slope is drawn steeper than in the lab, so that the parts show.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

TOP, FOOT = np.array([0.15, 0.62]), np.array([4.75, 0.0])
U = (FOOT - TOP) / np.hypot(*(FOOT - TOP))
N = np.array([-U[1], U[0]])
THICK = 0.06
SCALE = 2.55       # units of the drawing per metre along the board
S0 = 0.35          # the start line, from the top end
R = 0.09

ALT = ("A side view of a long board that rests with its left end on a stack of three books and its right end on the "
       "floor. Six short marks cross the board, numbered 0, 0.30, 0.60, 0.90, 1.20 and 1.50 m from the left. A ball "
       "sits on the board at the mark 0, and an open box stands on the floor at the right end of the board. Words "
       "name the books, the board, the ball, the tape marks and the box.")


def along(s, h=0.0):
    return TOP + s * U + h * N


@figure("s14-03-ramp-setup", size=(5.1, 1.6), alt=ALT)
def setup(c):
    ph.ground(c, -0.4, 5.6, y=0.0)
    for k in range(3):
        c.rounded_rect(-0.05 - 0.04 * (k % 2), 0.2 * k + 0.005, 0.75 - 0.03 * k, 0.2 * (k + 1) - 0.005, 0.02,
                       color="ink", width=style.CTRL, fill="muted!35" if k % 2 == 0 else "muted!15")
    c.text((-0.1, 0.3), "books", pos="left", gap=3)
    c.polygon([TOP, FOOT, FOOT + THICK * N, TOP + THICK * N], color="ink", width=style.CTRL, fill="muted!50")
    c.text(along(2.75, -0.02), "board", pos="below left", gap=2)
    for k in range(6):
        s = S0 + SCALE * 0.30 * k
        c.path([along(s, THICK), along(s, THICK + 0.1)], color="accent", width=style.VECTOR)
        words = "0" if k == 0 else f"{0.30 * k:.2f}" + (r"\,\mathrm{m}" if k == 5 else "")
        c.label(along(s, THICK + 0.1), words, pos="above right" if k == 0 else "above", gap=2)
    c.text(along(S0 + SCALE * 0.75, THICK + 0.42), "tape marks", pos="above", gap=0)
    ph.ball(c, along(S0 - R - 0.01, THICK + R), r=R, fill="accent", k=0.45)
    c.text(along(S0 - R, THICK + 2 * R), "ball", pos="above left", gap=3)
    c.region([(4.85, 0.32), (4.85, 0.0), (5.45, 0.0), (5.45, 0.32)], color="muted", k=0.8)
    c.path([(4.85, 0.32), (4.85, 0.0), (5.45, 0.0), (5.45, 0.32)], color="ink", width=style.CTRL)
    c.text((5.15, 0.32), "box", pos="above", gap=2)
