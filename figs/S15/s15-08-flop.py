"""S15, Chapter 8, fig:cmo-flop. A model of the Fosbury flop seen along the bar, with the jumper moving to the right,
head first, on the back. The body is the stick model of _s15_08b.py with round shares of the mass, not a measured
jump. At this moment the hips are above the bar while the head, the arms and the legs hang below its level on both
sides, so the centre of mass of the model lies below the bar (FLOP_BELOW). The bar sits below the stick line of the
hips by the half thickness of the body and a small gap; a dashed line marks the height of the bar.
"""

from _s15_08b import FLOP_BAR, FLOP_BELOW, POSE_FLOP, draw_body, joints

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

assert FLOP_BELOW > 0

ALT = ("A stick figure of a high jumper lying on the back in an arch over a bar, which is seen end on as a small dot. "
       "The hips are at the top of the arch, just above the bar. The trunk and the head slope down to the right, "
       "the arms hang down from the shoulders, and the thighs slope down to the left with the shanks hanging down. "
       "A dashed horizontal line runs through the bar, marked bar. A centre of mass sign sits just below the dashed "
       "line, under the hips.")


@figure("s15-08-flop", size=(3.2, 1.6), alt=ALT)
def fig(c):
    j = joints(*POSE_FLOP)
    y = FLOP_BAR[1]
    c.path([(-1.0, y), (1.0, y)], color="muted", width=style.CTRL, dash="dashed")
    draw_body(c, j)
    c.circle(FLOP_BAR, 0.03, color="ink", fill="ink")
    c.text((-0.95, y), "bar", pos="above left")
    ph.cm_mark(c, j["cm"], r=0.05)
