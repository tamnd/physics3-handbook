"""S14, Chapter 6, fig:inr-net-force (the still of the interactive inr-net-force). A box slides on a smooth floor,
drawn at equal steps of time (NET_STEPS pictures), with the open arrow of its velocity on each picture. On the left of
each row the box with its two forces (sketch lengths): (a) balanced, the steps are equal; (b) the net force points
forward, the steps grow; (c) the net force points backward, the steps shrink. The places and speeds come from net_x
and net_v of _s14_06a (squares and squares per step; a made-up scale). One canvas, the rows drawn by hand.
"""

from _s14_06a import NET_A, NET_STEPS, net_v, net_x, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.45            # units for each square
BW, BH = 0.22, 0.2  # the box
KV = 0.17           # units of the velocity arrow for each square per step
X0 = 1.25           # where the first picture stands
ROW = 0.95          # the distance between the rows
PUSH = {"zero": (0.32, 0.32), "forward": (0.45, 0.2), "back": (0.2, 0.45)}   # the forward and the backward push

ALT = ("Three rows, (a) to (c). In each row a small box on the left has two arrows on it, one forward and one "
       "backward, and on the right the box is drawn at equal steps of time as it slides to the right on a smooth "
       "floor, with an open velocity arrow above each picture. (a) The two arrows are equal: the steps are equal and "
       "the velocity arrows have the same length. (b) The forward arrow is longer: the steps and the velocity arrows "
       "grow. (c) The backward arrow is longer: the steps and the velocity arrows shrink.")


def row(c, y, letter, kind):
    a = NET_A[kind]
    c.text((-0.2, y + BH / 2), letter)
    # the box with its two forces
    m = (0.55, y + BH / 2)
    ph.block(c, m, BW, BH)
    fwd, back = PUSH[kind]
    c.arrow((m[0], m[1] + 0.035), (m[0] + fwd, m[1] + 0.035), color="ink", width=ph.FORCE)
    c.arrow((m[0], m[1] - 0.035), (m[0] - back, m[1] - 0.035), color="ink", width=ph.FORCE)
    # the pictures at equal times
    xs = [X0 + S * net_x(a, n) for n in range(NET_STEPS)]
    c.path([(X0 - 0.25, y), (xs[-1] + BW + 0.4, y)], color="ink", width=style.VECTOR)
    for n, x in enumerate(xs):
        ph.block(c, (x + BW / 2, y + BH / 2), BW, BH)
        L = KV * net_v(a, n)
        p = (x + BW / 2 - 0.04, y + BH + 0.12)
        open_arrow(c, p, (p[0] + L, p[1]), w=0.022, head=min(0.08, 0.6 * L))


@figure("s14-06-net-force", size=(5.2, 2.6), alt=ALT)
def net_force(c):
    for k, (letter, kind) in enumerate(zip(("(a)", "(b)", "(c)"), ("zero", "forward", "back"))):
        row(c, -k * ROW, letter, kind)
