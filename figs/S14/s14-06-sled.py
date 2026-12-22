"""S14, Chapter 6, fig:fst-sled. The sled of ex:fst-sled (SLED of _s14_06a: 60 N and 45 N to the right, 80 N to the
left, net 25 N to the right). (a) Seen from above: the sled, the three ropes to the children (circles), and the pull
of each rope from the point where the rope is tied. (b) The three pulls head to tail on one line (drawn on rows one
below the other so that they do not cover each other), and the net force in the accent. One canvas with both panels (the letters drawn as words), one scale:
0.015 units for each newton.
"""

from _s14_06a import SLED, SLED_NET

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.015          # units for each newton
SW, SH = 0.8, 0.5  # the sled, seen from above
ROPE = 1.35        # the length of a rope
F1, F2, F3 = SLED

ALT = ("Two panels. (a) A sled seen from above. Two ropes go to the right to two children, with arrows of 60 N and "
       "45 N to the right, and one rope goes to the left to a third child, with an arrow of 80 N to the left. (b) The "
       "three arrows head to tail: 60 N to the right, then 45 N to the right, then 80 N back to the left. A coloured "
       "arrow of 25 N to the right goes from the tail of the first arrow to the head of the last.")


def child(c, p):
    c.circle(p, 0.11, color="ink", width=style.CTRL, fill="muted!30")


@figure("s14-06-sled", size=(5.2, 2.6), alt=ALT)
def sled(a):
    b = a
    YA = 1.75          # the middle of the sled in (a)
    a.text((-2.75, YA), "(a)")
    a.text((-2.75, 0.45), "(b)")
    a.rounded_rect(-SW / 2, YA - SH / 2, SW / 2, YA + SH / 2, 0.12, color="ink", width=style.VECTOR, fill="muted!20")
    for y, f, pos in ((YA + 0.13, F1, "above"), (YA - 0.13, F2, "below"), (YA, F3, "above")):
        x0 = SW / 2 if f > 0 else -SW / 2
        s = 1 if f > 0 else -1
        a.path([(x0, y), (x0 + s * ROPE, y)], color="muted", width=style.CTRL)
        child(a, (x0 + s * (ROPE + 0.11), y))
        a.arrow((x0, y), (x0 + K * f, y), color="ink", width=ph.FORCE)
        a.label((x0 + K * f / 2, y), rf"{abs(f)}\,\mathrm{{N}}", pos=pos, gap=2.5)

    ys = (0.75, 0.5, 0.25)
    X = -0.9           # the tail of the first arrow in (b)
    x = X
    for k, (f, y) in enumerate(zip(SLED, ys)):
        if k:
            b.path([(x, ys[k - 1]), (x, y)], color="muted", width=style.CONSTR, dash="dotted")
        b.arrow((x, y), (x + K * f, y), color="ink", width=style.VECTOR)
        if f > 0:
            b.label((x + K * f / 2, y), rf"{f}\,\mathrm{{N}}", pos="above", gap=2)
        else:
            b.label((x + K * f / 2, y), rf"{abs(f)}\,\mathrm{{N}}", pos="below", gap=2)
        x += K * f
    b.path([(x, ys[-1]), (x, 0.0)], color="muted", width=style.CONSTR, dash="dotted")
    b.path([(X, 0.9), (X, 0.0)], color="muted", width=style.CONSTR)
    ph.force(b, (X, 0.0), (K * SLED_NET, 0.0))
    b.label((X + K * SLED_NET / 2, 0.0), rf"F_\text{{net}} = {SLED_NET}\,\mathrm{{N}}", pos="below", color="accent", gap=3)
