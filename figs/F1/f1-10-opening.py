"""F1, Chapter 10, fig:ssm-opening. A cloud of ink in still water at 1, 4 and 16 minutes (the Gaussian of
eq:ssm-gauss with D = 1e-9 m^2/s, drawn as rings at 0.5, 1, 1.5 and 2 standard deviations), and the Trinity fireball
at 0.94, 3.80 and 15.0 ms from Table 1 of Taylor (1950) (data/F1/taylor-trinity), drawn as discs with the dense shell
at the edge. The upper row draws each group at one scale, with a bar for the length. The lower row scales each picture
to the same width: twice the standard deviation of a cloud, or the radius of a fireball, is the same length.
"""

from phb.figlib import FULL, figure, style, tint

from _f1_05 import TRINITY
from _f1_10 import D_SMALL, width

INK_MIN = (1, 4, 16)
FIRE = [(0.94e-3, 36.3), (3.80e-3, 62.9), (15.0e-3, 106.5)]
assert all(p in TRINITY for p in FIRE)
SIG = [width(60 * m, D_SMALL) * 1e3 for m in INK_MIN]           # mm
HALF_F = 0.4                                                    # half the side of a frame
XS = [0.4, 1.28, 2.16, 3.14, 4.02, 4.9]
Y_UP, Y_LO = 1.62, 0.42
K_INK = 0.33 / (2 * SIG[-1])                                    # inches per mm in the upper row
K_FIRE = 0.33 / FIRE[-1][1]                                     # inches per m in the upper row
R_LO = 0.3                                                      # the scaled size in the lower row

ALT = ("Two groups of square grey frames, three for ink on the left, marked ink in still water, and three for the "
       "fireball on the right, marked Trinity fireball, each group in two rows. In the upper row the ink frames are "
       "marked 1 min, 4 min and 16 min, and hold a soft blue cloud of rings that grows from a small spot to a cloud "
       "that nearly fills the frame; a bar under them is marked 2 mm. The fireball frames are marked 0.94 ms, 3.80 "
       "ms and 15.0 ms, and hold a disc in the accent with a dark edge that grows from a small disc to one that "
       "nearly fills the frame; a bar under them is marked 50 m. In the lower row the three clouds are drawn the "
       "same size, and so are the three discs.")


def frame(c, x, y):
    c.rounded_rect(x - HALF_F, y - HALF_F, x + HALF_F, y + HALF_F, 0.03, color="muted", width=style.CTRL,
                   fill=tint("ink", 0.93))


def cloud(c, p, s):
    """Rings of the cloud at 2, 1.5, 1 and 0.5 standard deviations s (inches), darker inwards."""
    for k, t in ((2.0, 0.86), (1.5, 0.74), (1.0, 0.58), (0.5, 0.42)):
        c.circle(p, k * s, color=None, fill=tint("series1", t))


def fireball(c, p, r):
    c.circle(p, r, color="accent", width=1.2, fill=tint("accent", 0.6))


@figure("f1-10-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    for i, x in enumerate(XS):
        frame(c, x, Y_UP)
        frame(c, x, Y_LO)
        if i < 3:
            cloud(c, (x, Y_UP), SIG[i] * K_INK)
            cloud(c, (x, Y_LO), R_LO / 2)
            c.text((x, Y_UP + HALF_F), f"{INK_MIN[i]} min", pos="above", gap=3)
        else:
            t, r = FIRE[i - 3]
            fireball(c, (x, Y_UP), r * K_FIRE)
            fireball(c, (x, Y_LO), R_LO)
            c.text((x, Y_UP + HALF_F), f"{t * 1e3:.2f} ms" if t < 0.01 else f"{t * 1e3:.1f} ms", pos="above", gap=3)
    c.text((XS[1], Y_UP + HALF_F + 0.27), "ink in still water", pos="above", gap=3)
    c.text((XS[4], Y_UP + HALF_F + 0.27), "Trinity fireball", pos="above", gap=3)
    yb = Y_UP - HALF_F - 0.13
    for xc, length, lab in ((XS[1], 2 * K_INK, "2 mm"), (XS[4], 50 * K_FIRE, "50 m")):
        c.path([(xc - length / 2, yb), (xc + length / 2, yb)], color="ink", width=1.2)
        c.text((xc + length / 2, yb), lab, pos="right", gap=3)
