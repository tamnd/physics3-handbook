"""M3, Chapter 1, fig:cns-lab-setup. The set-up of lab:cns-pulley-block with n = 1, 2 and 4 strands, drawn as
sketches with the bottle the same size in each. The upper pulleys hang from a hook; the cord leaves the upper block
to a luggage scale in the hand. With n = 2 and 4 the cord is tied to the upper block and runs round the sheaves, so
that n strands hold the lower block. A tape beside the cord measures how far the hand and the bottle move, and a
mat lies under the bottle."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YU, R = 2.0, 0.13

ALT = ("Three sketches side by side, marked n equals 1, 2 and 4. In each, pulleys hang from a hook in the ceiling, a "
       "bottle hangs below over a mat on the floor, and the cord comes down on the right to a small box, the "
       "luggage scale, held by the hand. With n equals 1 the bottle hangs from the cord over one pulley. With n "
       "equals 2 it hangs from a second pulley held by two strands, and with n equals 4 from a double pulley held "
       "by four strands. A tape with marks stands beside the cord in the first sketch.")


def bottle(c, x, ytop):
    c.rounded_rect(x - 0.17, ytop - 0.58, x + 0.17, ytop - 0.1, 0.05, color="ink", width=ph.PART, fill="light")
    c.rounded_rect(x - 0.05, ytop - 0.1, x + 0.05, ytop, 0.02, color="ink", width=ph.PART, fill="light")
    return ytop - 0.58


def scale(c, x, ytop):
    c.segment((x, ytop), (x, ytop - 0.08), color="ink", width=ph.PART)
    c.rounded_rect(x - 0.08, ytop - 0.34, x + 0.08, ytop - 0.08, 0.03, color="ink", width=ph.PART, fill="light")
    c.segment((x, ytop - 0.34), (x, ytop - 0.42), color="ink", width=ph.PART)
    c.circle((x, ytop - 0.47), 0.05, color="ink", width=ph.PART)


def floor(c, x0, x1, xb):
    ph.ground(c, x0, x1, -0.6)
    c.rounded_rect(xb - 0.35, -0.6, xb + 0.35, -0.5, 0.03, color="ink", width=ph.PART, fill="light")


def cord(c, pts):
    c.path(pts, color="ink", width=ph.PART)




@figure("m3-01-lab-setup", size=(FULL, 2.3), panels=3, alt=ALT)
def setup(a, b, d):
    for cv in (a, b, d):
        cv.view(-0.85, 1.25, -0.75, 2.45)
        ph.ceiling(cv, -0.45, 0.55, 2.35)

    # n = 1
    a.segment((0.0, 2.35), (0.0, YU), color="ink", width=ph.PART)
    ph.pulley(a, (0.0, YU), R)
    a.arc((0.0, YU), R, 0, 180, color="ink", width=ph.PART)
    cord(a, [(-R, YU), (-R, 0.45)])
    yb = bottle(a, -R, 0.45)
    cord(a, [(R, YU), (R, 0.7)])
    scale(a, R, 0.7)
    floor(a, -0.8, 1.2, -R)
    a.segment((1.05, -0.5), (1.05, 1.7), color="muted", width=1.4)
    for k in range(12):
        y = -0.5 + 0.2 * k
        a.segment((1.05, y), (1.13, y), color="muted", width=style.CTRL)
    a.text((1.13, 1.7), "tape", pos="above left", gap=2, color="mutedtext")
    a.text((R + 0.08, 0.5), "scale", pos="right", gap=2)
    a.text((-R + 0.35, -0.5), "mat", pos="above right", gap=2)
    a.caption = "$n = 1$"

    # n = 2: upper pulley at 0.1, lower pulley at -0.2
    b.segment((0.1, 2.35), (0.1, YU), color="ink", width=ph.PART)
    b.segment((-0.33, 2.35), (-0.33, YU - 0.1), color="ink", width=ph.PART)
    ph.pulley(b, (0.1, YU), R)
    yl = 1.0
    ph.pulley(b, (-0.2, yl), R)
    cord(b, [(-0.33, YU - 0.1), (-0.33, yl)])
    b.arc((-0.2, yl), R, 180, 360, color="ink", width=ph.PART)
    cord(b, [(-0.07, yl), (-0.07, YU)])
    b.arc((0.1, YU), R, 0, 180, color="ink", width=ph.PART)
    cord(b, [(0.23, YU), (0.23, 0.7)])
    scale(b, 0.23, 0.7)
    cord(b, [(-0.2, yl), (-0.2, 0.45)])
    bottle(b, -0.2, 0.45)
    floor(b, -0.8, 1.2, -0.2)
    b.caption = "$n = 2$"

    # n = 4: two double pulleys, as in fig:cns-lever-block
    ups, los = [-0.1, 0.36], [-0.33, 0.13]
    d.segment((0.13, 2.35), (0.13, YU + 0.18), color="ink", width=ph.PART)
    d.segment((-0.5, YU + 0.18), (0.55, YU + 0.18), color="ink", width=1.4)
    for x in ups:
        d.segment((x, YU + 0.18), (x, YU), color="ink", width=ph.PART)
        ph.pulley(d, (x, YU), R)
    d.segment((-0.46, YU + 0.18), (-0.46, YU - 0.1), color="ink", width=ph.PART)
    yl = 1.0
    d.segment((-0.4, yl - 0.2), (0.2, yl - 0.2), color="ink", width=1.4)
    for x in los:
        d.segment((x, yl), (x, yl - 0.2), color="ink", width=ph.PART)
        ph.pulley(d, (x, yl), R)
    cord(d, [(-0.46, YU - 0.1), (-0.46, yl)])
    d.arc((-0.33, yl), R, 180, 360, color="ink", width=ph.PART)
    cord(d, [(-0.2, yl), (-0.2, YU)])
    d.arc((-0.1, YU), R, 0, 180, color="ink", width=ph.PART)
    cord(d, [(0.03, YU), (0.03, yl)])
    d.arc((0.13, yl), R, 180, 360, color="ink", width=ph.PART)
    cord(d, [(0.26, yl), (0.26, YU)])
    d.arc((0.36, YU), R, 0, 180, color="ink", width=ph.PART)
    cord(d, [(0.49, YU), (0.49, 0.7)])
    scale(d, 0.49, 0.7)
    cord(d, [(-0.1, yl - 0.2), (-0.1, 0.45)])
    bottle(d, -0.1, 0.45)
    floor(d, -0.8, 1.2, -0.1)
    d.caption = "$n = 4$"
