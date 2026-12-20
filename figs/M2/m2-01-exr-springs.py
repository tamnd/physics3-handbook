"""M2, Chapter 1, fig:sho-exr-springs, for exr:sho-two-springs.

(a) A block of mass m on a smooth floor between two walls, joined to the left wall by a spring k1 and to the right
wall by a spring k2. (b) A block hanging from two springs joined end to end: k1 from the ceiling, then k2.
"""


from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("(a) A block labelled m on a floor between two walls. A spring labelled k 1 joins the left wall to the block, "
       "and a spring labelled k 2 joins the block to the right wall. (b) A block labelled m hangs from two springs "
       "joined end to end below a ceiling: the upper spring is labelled k 1 and the lower one k 2.")


@figure("m2-01-exr-springs", size=(FULL, 2.4), panels=2, ratios=(1.35, 0.65), share=False, alt=ALT)
def springs(a, b):
    ph.wall(a, 0, 0, 1.0, side="left")
    ph.wall(a, 4.4, 0, 1.0, side="right")
    ph.ground(a, 0, 4.4, 0)
    ph.spring(a, (0, 0.4), (1.7, 0.4), coils=6, width=0.24, label="k_1", pos="above")
    ph.block(a, (2.2, 0.4), 1.0, 0.8, label="m", fill="ink")
    ph.spring(a, (2.7, 0.4), (4.4, 0.4), coils=6, width=0.24, label="k_2", pos="above")
    a.caption = "between two walls"

    ph.ceiling(b, -0.6, 0.6, 2.6)
    ph.spring(b, (0, 2.6), (0, 1.65), coils=5, width=0.24, label="k_1", pos="right")
    b.circle((0, 1.65), 0.04, color=None, fill="ink")
    ph.spring(b, (0, 1.65), (0, 0.7), coils=5, width=0.24, label="k_2", pos="right")
    ph.block(b, (0, 0.35), 0.7, 0.7, label="m", fill="ink")
    b.caption = "end to end"
