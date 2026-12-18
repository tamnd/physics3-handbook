"""M1, Chapter 4, fig:pulley-systems. Three ways to lift a load of weight W with an ideal rope at a constant speed.

(a) One fixed pulley: the rope goes over it, and the pull is W downward. (b) One pulley that moves with the load: the
rope is tied to the ceiling, goes under the moving pulley and up to the hand; two parts hold the load, so the pull is
W/2. (c) A block and tackle: two pulleys in a fixed block and two in a moving block. The rope is tied to the fixed
block, goes down and up four times, and ends at the hand; four parts hold the moving block, so the pull is W/4. Below
each setup: the free-body diagram of the moving part with the load, with the weight W (1.6 units) and n tensions of
W/n each, drawn to one scale. The arrows of the pull of the hand show its direction; they have one length.
"""

from _m1_04 import BODY, PUSH, TENSION, WEIGHT, block, ceiling, force, pulley

from phb.figlib import FULL, figure, style, tint

R = 0.3
WL = 1.6                       # the length of the arrow of the weight W
ROPE = tint("series2", 0.35)
RW = 1.6                       # the width of the rope line
CASE = tint("ink", 0.93)

ALT = ("Three panels, each with a setup above and a free-body diagram below. (a) A rope over one fixed pulley hung "
       "from the ceiling: a load on one side, and a hand pulls down on the other side with W. Below: the load with one "
       "tension up and the weight W down, of equal length. (b) A rope tied to the ceiling goes down, under a pulley that "
       "carries the load, and up to a hand that pulls up with W over 2. Below: two tensions up, each half the length "
       "of the weight. (c) A block and tackle: a fixed block with two pulleys and a moving block with two pulleys; "
       "four parts of the rope run between them, and the hand pulls down on the free end with W over 4. Below: four "
       "tensions up, each a quarter of the length of the weight.")


def rope(c, p, q):
    c.segment(p, q, color=ROPE, width=RW)


def over(c, centre):
    c.arc(centre, R, 0, 180, color=ROPE, width=RW)


def under(c, centre):
    c.arc(centre, R, 180, 360, color=ROPE, width=RW)


def fbd(c, n, x0=0.0, w=0.9):
    """The moving part with the load as a box, with n tensions of W/n up and the weight W down."""
    y = -6.0
    block(c, (x0, y), w, 0.5, fill=BODY)
    xs = [x0 - w / 2 + w * (i + 0.5) / n for i in range(n)]
    for i, x in enumerate(xs):
        force(c, (x, y + 0.25), (0, WL / n), "F_T" if i == 0 else None, color=TENSION, pos="left")
    force(c, (x0, y - 0.25), (0, -WL), "W", color=WEIGHT, pos="right")


def load(c, top):
    block(c, (0, top - 0.4), 0.8, 0.8, fill=BODY, label="W")


@figure("m1-04-pulley-systems", size=(FULL, 3.4), panels=3, ratios=(1.0, 1.0, 1.3), alt=ALT)
def pulleys(a, b, c):
    # (a) one fixed pulley
    ceiling(a, -0.8, 0.8, 1.0)
    a.segment((0, 0), (0, 1.0), color="ink", width=style.VECTOR)
    over(a, (0, 0))
    pulley(a, (0, 0), R * 0.85)
    rope(a, (-R, 0), (-R, -2.5))
    rope(a, (R, 0), (R, -1.4))
    force(a, (R, -1.4), (0, -WL * 0.5), "W", color=PUSH, pos="right")
    block(a, (-R, -2.9), 0.8, 0.8, fill=BODY, label="W")
    fbd(a, 1)

    # (b) one moving pulley
    ceiling(b, -0.9, -0.1, 1.0)
    rope(b, (-R, 1.0), (-R, -1.6))
    under(b, (0, -1.6))
    pulley(b, (0, -1.6), R * 0.85)
    rope(b, (R, -1.6), (R, 0.0))
    force(b, (R, 0.0), (0, WL * 0.5), "W/2", color=PUSH, pos="right")
    b.segment((0, -1.6), (0, -2.5), color="ink", width=style.VECTOR)
    load(b, -2.5)
    fbd(b, 2)

    # (c) a block and tackle with four parts of the rope on the moving block
    ceiling(c, -0.6, 1.2, 1.0)
    c.segment((0.3, 0.45), (0.3, 1.0), color="ink", width=style.VECTOR)
    c.rounded_rect(-1.1, -0.45, 1.65, 0.45, 0.15, fill=CASE, color="ink", width=style.CTRL)
    c.rounded_rect(-1.05, -2.25, 1.05, -1.35, 0.15, fill=CASE, color="ink", width=style.CTRL)
    U1, U2, L1, L2 = (0, 0), (1.2, 0), (-0.6, -1.8), (0.6, -1.8)
    for p in (U1, U2, L1, L2):
        pulley(c, p, R * 0.85)
    c.point((-0.9, -0.45), r=1.6)
    rope(c, (-0.9, -0.45), (-0.9, -1.8))
    under(c, L1)
    rope(c, (-0.3, -1.8), (-0.3, 0))
    over(c, U1)
    rope(c, (0.3, 0), (0.3, -1.8))
    under(c, L2)
    rope(c, (0.9, -1.8), (0.9, 0))
    over(c, U2)
    rope(c, (1.5, 0), (1.5, -1.2))
    force(c, (1.5, -1.2), (0, -WL * 0.5), "W/4", color=PUSH, pos="right")
    c.segment((0, -2.25), (0, -2.5), color="ink", width=style.VECTOR)
    load(c, -2.5)
    fbd(c, 4, w=1.4)
