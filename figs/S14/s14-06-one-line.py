"""S14, Chapter 6, fig:inr-one-line. Two forces on a box on one line (ONE_LINE of _s14_06a), the positive direction
to the right: (a) 30 N and 20 N to the right, net +50 N; (b) 30 N to the right and 20 N to the left, net +10 N;
(c) 30 N each way, net 0 (balanced). Left: the box with the two forces from its middle (drawn a little apart so that
they do not cover each other). Right: the same forces head to tail, and the net force in the accent. One canvas, in
inches; scale 0.03 in for each newton.
"""

from _s14_06a import ONE_LINE

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.03           # in for each newton
XB = 1.3           # the middle of the box
X0 = 2.85          # the start of the head-to-tail sum
DY = 0.07          # how far apart the two forces on the box are drawn
ROW = 0.85         # the distance between the rows

ALT = ("Three rows, (a) to (c). In each row a box on the left has two arrows from its middle, and on the right the "
       "same two arrows are drawn head to tail, with a coloured arrow for the net force. (a) Arrows of 30 N and 20 N "
       "both point to the right, and the net force is +50 N. (b) 30 N points to the right and 20 N to the left, and "
       "the net force is +10 N. (c) 30 N points to the right and 30 N to the left; the head-to-tail arrows end where "
       "they start, and the net force is 0.")


def row(c, y, letter, f1, f2, net):
    c.text((-0.25, y), letter)
    ph.block(c, (XB, y), 0.36, 0.3)
    for f, dy in ((f1, DY), (f2, -DY)):
        c.arrow((XB, y + dy), (XB + K * f, y + dy), color="ink", width=style.VECTOR)
        c.label((XB + K * f, y + dy), rf"{abs(f)}\,\mathrm{{N}}", pos="right" if f > 0 else "left", gap=2)
    x1 = X0 + K * f1
    c.arrow((X0, y + 0.12), (x1, y + 0.12), color="ink", width=style.VECTOR)
    c.arrow((x1, y), (x1 + K * f2, y), color="ink", width=style.VECTOR)
    c.path([(x1, y + 0.12), (x1, y)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(X0, y + 0.2), (X0, y - 0.18)], color="muted", width=style.CONSTR)
    if net:
        c.arrow((X0, y - 0.12), (X0 + K * net, y - 0.12), color="accent", width=1.2)
        c.label((X0 + K * net / 2, y - 0.14), rf"F_\text{{net}} = +{net}\,\mathrm{{N}}", pos="below", color="accent")
    else:
        c.point((X0, y - 0.12), color="accent", r=2.2)
        c.label((X0, y - 0.14), r"F_\text{net} = 0", pos="below", color="accent")


@figure("s14-06-one-line", size=(4.6, 2.5), alt=ALT)
def one_line(c):
    for k, (letter, ((f1, f2), net)) in enumerate(zip(("(a)", "(b)", "(c)"), ONE_LINE)):
        row(c, -k * ROW, letter, f1, f2, net)
