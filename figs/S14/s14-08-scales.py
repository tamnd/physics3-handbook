"""S14, Chapter 8, fig:trd-scales (sec:trd-third-law). Two spring scales hooked together, drawn in three rows. (a)
Two hands pull the two free ends; (b) the end of scale 1 is tied to a wall hook and one hand pulls scale 2; (c) the
same as (b) with a harder pull. In each row the two pointers stand at the same tick: each scale reads the pull of the
other one. No values (the lab of sec:trd-scales-lab measures them).
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Three rows, each with two spring scales hooked together in a line. Each scale has a case with five ticks and "
       "a pointer. (a) A hand at each end pulls outward; the pointers of scale 1 and scale 2 stand at the third tick. "
       "(b) Scale 1 is tied to a wall on the left, and a hand pulls scale 2 to the right; both pointers stand at the "
       "third tick. (c) The same as (b), but both pointers stand at the fifth tick.")

L, W = 0.6, 0.14             # the length and the width of the case of a scale


def scale(c, x0, y, tick, name):
    """A spring scale lying along the line y, its case from x0 to x0 + L, with its pointer at the tick `tick` (1 to 5)
    and its name under it. The hook end is on the right."""
    c.rounded_rect(x0, y - W / 2, x0 + L, y + W / 2, 0.02, color="ink", width=style.CTRL, fill="muted!20")
    for k in range(1, 6):
        x = x0 + 0.1 + k * 0.08
        c.path([(x, y + 0.2 * W), (x, y + 0.45 * W)], color="ink", width=style.CONSTR)
    xp = x0 + 0.1 + tick * 0.08
    c.path([(xp - 0.025, y - 0.3 * W), (xp + 0.025, y - 0.3 * W), (xp, y + 0.12 * W)], color="ink", width=style.CTRL,
           closed=True, fill="accent")
    c.text((x0 + L / 2, y - W / 2), name, pos="below", gap=2)


def hand(c, x, y, side):
    """A fist at x on the line y, with its arm going off to the left (side=-1) or to the right (side=1)."""
    c.path([(x, y), (x + side * 0.3, y + 0.08)], color="ink", width=3.0)
    c.rounded_rect(x - 0.05, y - 0.05, x + 0.05, y + 0.05, 0.025, color="ink", width=style.CTRL, fill="white")


def row(c, y, tick, wall):
    """One row: scale 1 on the left, scale 2 on the right, hooked together."""
    if wall:
        ph.wall(c, 0.0, y - 0.18, y + 0.18, side="left")
    else:
        hand(c, 0.0, y, -1)
    c.path([(0.0, y), (0.15, y)], color="ink", width=style.CTRL)
    scale(c, 0.15, y, tick, "scale 1")
    c.path([(0.15 + L, y), (0.97, y)], color="ink", width=style.CTRL)
    c.circle((0.94, y), 0.03, color="ink", width=style.CTRL)
    c.path([(0.97, y), (1.05, y)], color="ink", width=style.CTRL)
    scale(c, 1.05, y, tick, "scale 2")
    c.path([(1.05 + L, y), (1.85, y)], color="ink", width=style.CTRL)
    hand(c, 1.85, y, 1)


@figure("s14-08-scales", size=(4.4, 2.0), alt=ALT)
def scales(c):
    for y, tick, wall, tag in ((0.9, 3, False, "(a)"), (0.45, 3, True, "(b)"), (0.0, 5, True, "(c)")):
        row(c, y, tick, wall)
        c.text((-0.45, y), tag, pos="center")
