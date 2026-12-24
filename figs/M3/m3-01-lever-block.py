"""M3, Chapter 1, fig:cns-lever-block. Balance by virtual work, in the house style: applied forces solid in the
accent, forces of constraint dashed in the accent, virtual displacements dotted. (a) A lever on a pivot, at rest and,
dashed, turned by a small angle (drawn much larger, DTH): your push F_1 at the distance d_1, the load F_2 at d_2. (b)
A pulley block of four strands: two double pulleys, the cord tied to the upper block, round the four sheaves and down
to the hand. The four strands at the left hold the lower block and the bottle; the hand moves by delta s and the
bottle by delta s / 4. This figure is the still of the moving figure cns-virtual."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D1, D2, DTH = 1.5, 0.6, math.radians(9)

ALT = ("(a) A bar on a triangular pivot, longer on the left. An arrow F 1 pushes down on the left end, at the "
       "distance d 1 from the pivot, and a block on the right end has a weight arrow F 2, at the distance d 2. A "
       "dashed copy of the bar is turned a little, left end down. Dotted arrows show the left end going down by d "
       "1 delta theta and the right end going up by d 2 delta theta. A dashed arrow at the pivot points up. (b) "
       "Two double pulleys, one hanging from a hook in the ceiling and one below it carrying a bottle. One cord is "
       "tied to the upper block, runs down and up round the four sheaves, and leaves the upper block to the "
       "right, down to a hand. Four strands join the two blocks. An arrow F at the hand points down, with a "
       "dotted arrow delta s. The bottle has a weight arrow m g down and a dotted arrow delta s over 4 up. A "
       "dashed arrow at the hook points up.")


def vdisp(c, p, v, label=None, pos="auto"):
    c.arrow(p, np.asarray(p, float) + np.asarray(v, float), color="ink", width=style.VECTOR, dash="dotted")
    if label:
        c.label(np.asarray(p, float) + np.asarray(v, float), label, pos=pos, gap=2)


def turn(v, a):
    return np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])


@figure("m3-01-lever-block", size=(FULL, 2.6), panels=2, alt=ALT)
def lever_block(a, b):
    # (a) the lever
    a.view(-2.05, 1.2, -1.2, 1.45)
    piv = np.array([0.0, 0.0])
    a.path([piv, (-0.18, -0.32), (0.18, -0.32)], color="ink", width=ph.PART, closed=True, fill="light")
    ph.ground(a, -0.5, 0.5, -0.32)
    a.segment((-D1 - 0.1, 0), (D2 + 0.1, 0), color="ink", width=2.2)
    a.segment(turn((-D1 - 0.1, 0), DTH), turn((D2 + 0.1, 0), DTH), color="muted", width=style.CTRL,
              dash="dashed")
    ph.force(a, (-D1, 0.75), (0, -0.7), r"F_1", pos="left")
    blk = ph.block(a, (D2, 0.17), 0.3, 0.3)
    ph.force(a, blk.center, (0, -0.85), r"F_2", pos="right")
    vdisp(a, (-D1, -0.05), (0, -D1 * DTH - 0.05))
    a.label((-D1, -0.3), r"d_1\,\delta\theta", pos="left", gap=3)
    vdisp(a, (D2 + 0.22, 0.0), (0, D2 * DTH + 0.12))
    a.label((D2 + 0.22, 0.12), r"d_2\,\delta\theta", pos="right", gap=3)
    a.arrow(piv, piv + np.array([0, 0.6]), color="accent", width=style.VECTOR, dash="dashed")
    ph.dimension(a, (-D1, 0), (0, 0), "d_1", offset=-0.85)
    ph.dimension(a, (0, 0), (D2, 0), "d_2", offset=-0.85)
    a.caption = "lever"

    # (b) the pulley block of four strands
    b.view(-1.05, 1.25, -0.75, 2.75)
    yu, yl, r = 2.0, 0.85, 0.15
    ups, los = [-0.1, 0.5], [-0.4, 0.2]
    ph.ceiling(b, -0.5, 0.6, 2.55)
    b.segment((0.2, 2.55), (0.2, yu + 0.22), color="ink", width=ph.PART)
    b.segment((-0.6, yu + 0.22), (0.7, yu + 0.22), color="ink", width=1.6)
    for x in ups:
        b.segment((x, yu + 0.22), (x, yu), color="ink", width=ph.PART)
        ph.pulley(b, (x, yu), r)
    b.segment((-0.55, yu + 0.22), (-0.55, yu - 0.05), color="ink", width=ph.PART)
    b.segment((-0.45, yl - 0.25), (0.25, yl - 0.25), color="ink", width=1.6)
    for x in los:
        b.segment((x, yl), (x, yl - 0.25), color="ink", width=ph.PART)
        ph.pulley(b, (x, yl), r)
    # the cord: tied at the upper bar, then round lower, upper, lower, upper
    cord = [(-0.55, yu - 0.05), (-0.55, yl)]
    b.segment(*cord, color="ink", width=ph.PART)
    b.arc((-0.4, yl), r, 180, 360, color="ink", width=ph.PART)
    b.segment((-0.25, yl), (-0.25, yu), color="ink", width=ph.PART)
    b.arc((-0.1, yu), r, 0, 180, color="ink", width=ph.PART)
    b.segment((0.05, yu), (0.05, yl), color="ink", width=ph.PART)
    b.arc((0.2, yl), r, 180, 360, color="ink", width=ph.PART)
    b.segment((0.35, yl), (0.35, yu), color="ink", width=ph.PART)
    b.arc((0.5, yu), r, 0, 180, color="ink", width=ph.PART)
    hand = np.array([0.65, 0.35])
    b.segment((0.65, yu), hand, color="ink", width=ph.PART)
    ph.force(b, hand, (0, -0.6), "F", pos="right")
    vdisp(b, hand + np.array([0.25, 0.25]), (0, -0.45), r"\delta s", pos="right")
    # the bottle under the lower block
    b.segment((-0.1, yl - 0.25), (-0.1, 0.32), color="ink", width=ph.PART)
    b.rounded_rect(-0.3, -0.35, 0.1, 0.22, 0.06, color="ink", width=ph.PART, fill="light")
    b.rounded_rect(-0.16, 0.22, -0.04, 0.32, 0.02, color="ink", width=ph.PART, fill="light")
    b.label((-0.1, -0.06), "m", pos="center")
    ph.force(b, (-0.1, -0.35), (0, -0.4), "mg", pos="left")
    vdisp(b, (-0.62, 0.0), (0, 0.3), r"\delta s/4", pos="left")
    b.arrow((0.32, yu + 0.22), (0.32, 2.5), color="accent", width=style.VECTOR, dash="dashed")
    b.caption = "pulley block"
