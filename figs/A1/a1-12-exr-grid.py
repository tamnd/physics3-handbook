"""A1, Chapter 12, exr:bbg-grid-speeds. Four galaxies A, B, C, D on a line, 10 Mpc apart today, and the same four
after the scale factor has grown by 1 percent. The growth is drawn 15 times larger than 1 percent so that it can
be seen; the drawing keeps A in place, as A sees it. The exercise asks for the speeds, so the figure gives none.

Every distance grows by the same factor, 1.01, so a galaxy at d moves out by 0.01 d (the homogeneous expansion of
fig:bbg-grid; carroll2007, section 27.2). The program checks the spacing, the growth and the drawing.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

SPACING = 10.0                                  # Mpc, today
GROWTH = 1.01                                   # the scale factor grows by 1 percent
DRAWN = 1.15                                    # the growth as drawn
UNIT = 0.3                                      # drawing units per Mpc
NAMES = "ABCD"
TODAY = UNIT * SPACING * np.arange(4)
LATER = DRAWN * TODAY

assert np.allclose(np.diff(TODAY), UNIT * SPACING) and np.allclose(LATER, DRAWN * TODAY)
assert DRAWN - 1 == 15 * (GROWTH - 1) or abs((DRAWN - 1) - 15 * (GROWTH - 1)) < 1e-12

ALT = ("Two rows of four dots, the galaxies A, B, C and D on a line. Top row, today: the dots are evenly spaced, "
       "and the gap from A to B is marked 10 Mpc. Bottom row, after the scale factor has grown by 1 percent: the "
       "same four dots, A in the same place and the others farther out, with dashed lines down from their places "
       "of today. A note says that the growth is drawn larger than 1 percent.")


@figure("a1-12-exr-grid", size=(WIDE, 1.35), alt=ALT)
def exr_grid(c):
    y1, y0 = 1.3, 0.0
    c.path([(-0.4, y1), (LATER[-1] + 0.5, y1)], color="light", width=style.CONSTR)
    c.path([(-0.4, y0), (LATER[-1] + 0.5, y0)], color="light", width=style.CONSTR)
    for name, x, x2 in zip(NAMES, TODAY, LATER):
        c.point((x, y1), color="ink", r=2.2, label=name, pos="above")
        c.path([(x, y1 - 0.12), (x, y0 + 0.12)], color="muted", width=style.CONSTR, dash="dashed")
        c.point((x2, y0), color="accent", r=2.2, label=name, pos="below", lcolor="ink")
    c.path([(TODAY[0], y1 + 0.7), (TODAY[1], y1 + 0.7)], width=style.CTRL, arrow="<->")
    c.text(((TODAY[0] + TODAY[1]) / 2, y1 + 0.7), "10 Mpc", pos="above", gap=1)
    c.text((-0.7, y1), "today", pos="left", gap=0)
    c.text((-0.7, y0), r"$a$ grows by 1 percent", pos="left", gap=0)
    c.text((LATER[-1] + 0.5, y0 - 0.95), "growth drawn larger than 1 percent", pos="left", gap=0, color="muted")
