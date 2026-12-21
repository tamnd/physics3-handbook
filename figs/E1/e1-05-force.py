"""E1, Chapter 5, fig:cap-force. Two horizontal plates, +Q above (accent) and -Q below (ink), the gap 1.2 units.
Column 1: the field of the upper plate by itself, E/2 away from it on both sides (up above it, down below it, also
below the lower plate). Column 2: the field of the lower plate by itself, E/2 toward it on both sides. Column 3: the
sum, E down between the plates and 0 outside. On the right, the forces on the plates: QE/2 down on the upper plate,
QE/2 up on the lower one."""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("Two horizontal plates, plus Q above and minus Q below. A first column of thin arrows shows the field of the "
       "upper plate, E over 2, pointing away from it above and below. A second column shows the field of the lower "
       "plate, E over 2, pointing toward it from above and below. A third column shows the sum: E pointing down "
       "between the plates and zero above and below. On the right, thick arrows show the force one half Q E on the "
       "upper plate pointing down and on the lower plate pointing up.")

BLUE = "ink"


@figure("e1-05-force", size=(WIDE, 2.6), alt=ALT)
def force(c):
    c.view(-0.4, 5.4, -1.25, 2.85)
    xa, xb, yt, yb = 0.0, 4.6, 1.2, 0.0
    c.segment((xa, yt), (xb, yt), color="accent", width=2.4)
    c.segment((xa, yb), (xb, yb), color="ink", width=2.4)
    c.label((xa, yt), "+Q", pos="left", color="accent")
    c.label((xa, yb), "-Q", pos="left")
    L = 0.45
    # the field of the upper plate: away from it
    x = 0.5
    for y0, s in ((yt + 0.15, 1), (yt - 0.15, -1), (yb - 0.15, -1)):
        c.arrow((x, y0), (x, y0 + s * L), color="accent", width=0.7)
    c.label((x, yt + 0.15 + L), r"E/2", pos="above", color="accent")
    # the field of the lower plate: toward it
    x = 1.75
    for y0, s in ((yt + 0.15 + L, -1), (yb + 0.15 + L, -1), (yb - 0.15 - L, 1)):
        c.arrow((x, y0), (x, y0 + s * L), color=BLUE, width=0.7)
    c.label((x, yt + 0.15 + L), r"E/2", pos="above", color=BLUE)
    # the sum
    x = 2.95
    c.arrow((x, yt - 0.12), (x, yb + 0.12), color="ink", width=1.0, label="E", pos="right", at=0.5)
    c.label((x, yt + 0.4), "0", pos="center")
    c.label((x, yb - 0.4), "0", pos="center")
    c.text((0.5, 2.55), "upper plate", pos="center", size="footnotesize")
    c.text((1.75, 2.55), "lower plate", pos="center", size="footnotesize")
    c.text((2.95, 2.55), "sum", pos="center", size="footnotesize")
    # the forces on the plates
    x = 4.0
    ph.force(c, (x, yt), (0, -0.45), label=r"\frac{1}{2}QE", at=0.5, pos="right")
    ph.force(c, (x, yb), (0, 0.45), label=r"\frac{1}{2}QE", at=0.5, pos="right")
