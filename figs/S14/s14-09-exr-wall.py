"""S14, Chapter 9, fig:wgt-exr-wall (exr:wgt-wall, made up). A book of 0.60 kg (WALL_M of _s14_09c) is pressed flat
against a wall by a hand. The wall is hatched on its left; the book stands upright with its cover on the wall; a
forearm comes from the right and its palm presses the middle of the book. One push arrow, level, onto the book above
the forearm: the push of the hand, 15 N (WALL_P1). The forces of the wall and the weight are not drawn: the problem
asks for them. One canvas in inches.
"""

from _s14_09c import WALL_M, WALL_P1

from phb.figlib import figure, style
from phb.figlib import physics as ph

T, BH = 0.09, 0.62            # the thickness and the height of the book
YC = 0.75                     # the height of the middle of the book
L = 0.55                      # the length of the push arrow

assert (WALL_M, WALL_P1) == (0.60, 15.0)

ALT = ("A wall, hatched on its left, and a closed book that stands upright with its cover flat on the wall, marked "
       "book, 0.60 kg. A forearm comes from the right, and its palm presses the middle of the book. Above the forearm a "
       "level arrow points left onto the book, marked push of the hand, 15 N.")


@figure("s14-09-exr-wall", size=(3.3, 1.5), alt=ALT)
def wall(c):
    ph.wall(c, 0.0, 0.0, 1.45, side="left")
    c.rounded_rect(0.0, YC - BH / 2, T, YC + BH / 2, 0.012, color="ink", width=style.CTRL, fill="muted!25")
    c.rounded_rect(0.0, YC - BH / 2, T, YC - BH / 2 + 0.05, 0.012, color="ink", width=style.CTRL, fill="muted!55")
    # the forearm and the palm
    c.rounded_rect(T, YC - 0.1, T + 0.07, YC + 0.1, 0.03, color="ink", width=style.CTRL, fill="muted!15")
    c.path([(T + 0.07, YC + 0.045), (1.7, YC + 0.045)], color="ink", width=style.CTRL)
    c.path([(T + 0.07, YC - 0.045), (1.7, YC - 0.045)], color="ink", width=style.CTRL)
    ph.force(c, (T + L + 0.02, YC + 0.2), (-L, 0.0), kind="push")
    c.text((T + L + 0.02, YC + 0.2), "push of the hand, 15 N", pos="right", gap=4)
    c.text((T + 0.08, YC - BH / 2 + 0.06), "book, 0.60 kg", pos="right", gap=4)
