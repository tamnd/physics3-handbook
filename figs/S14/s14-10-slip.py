"""S14, Chapter 10, fig:frc-slip (sec:frc-on-a-slope). The book of 2.0 kg on a board 1.0 m long, with mu_s = 0.50
(SLIP_* of _s14_10a.py, made up), as the top of the board is lifted from h = 0 to 1.0 m. The friction needed to hold
the book, F_par = F_g h / L, grows; the limit of static friction, mu_s F_N = mu_s F_g d / L, shrinks. They cross at
h = 0.447 m, where h / d = mu_s = 0.50 and both are 8.77 N. Left of the cross the book stays at rest; right of it,
it slides.
"""

import numpy as np

from _s14_10a import BOOK_L, SLIP_H, limit, needed

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A graph of force in newtons, from 0 to 20, against the height h of the top of the board in metres, from 0 "
       "to 1. A straight line through zero rises to the right, marked F parallel: the friction needed to hold the "
       "book. A curve marked mu s F N starts at about 10 newtons and falls to zero at a height of 1 metre: the "
       "limit of the friction. The line and the curve cross at a dot marked the slip, where a dotted line drops to "
       "the axis. To the left of the cross the words book at rest, to the right book slides.")


@figure("s14-10-slip", size=(4.7, 2.3), aspect="auto", alt=ALT)
def slip(c):
    f = ph.Frame(c, (0, 1.0), (0, 20), box=(0, 0, 4.0, 2.0))
    f.axes("h", r"\text{force}", "m", "N", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(0, 5, 10, 15, 20))
    hs = BOOK_L * np.sin(np.linspace(0.0, np.pi / 2, 181))     # dense near h = L, where the curve drops
    c.path([f(h, needed(h)) for h in hs], color="series1", width=style.CURVE)
    c.path([f(h, limit(h)) for h in hs], color="series2", width=style.CURVE)
    y = needed(SLIP_H)
    c.path([f(SLIP_H, 0), f(SLIP_H, y)], color="muted", width=style.CTRL, dash="dotted")
    f.point(SLIP_H, y, r=2.0, color="ink")
    c.text(f(SLIP_H, y), "the slip", pos="above", gap=6)
    c.label(f(0.82, needed(0.82)), r"F_\parallel", pos="above left", gap=3, color="series1")
    c.label(f(0.15, limit(0.15)), r"\mu_s F_N", pos="above", gap=4, color="series2")
    c.text(f(0.2, 17), "book at rest", pos="center")
    c.text(f(0.75, 2.5), "book slides", pos="center")
