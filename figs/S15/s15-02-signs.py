"""S15, Chapter 2, fig:wrk-signs (sec:wrk-angle, eq:wrk-angle). The sign of the work, three panels at one scale
(metres): a box 0.6 m by 0.4 m on a level floor, its displacement an open arrow under the floor to the right, and a
force F on it, a solid arrow 0.8 m long from the middle of the box at the angle theta to the displacement, with a
dotted line along the displacement from the middle and the arc of the angle; the label of the angle sits inside
the arc, off both lines. (a) 30 degrees: positive work. (b) 90 degrees: zero work. (c) 150 degrees: negative work.
"""

from _s15_02b import angle_mark, open_arrow, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

BW, BH, F = 0.6, 0.4, 0.8      # the box and the length of the force drawn (m)
ANGLES = (30, 90, 150)
AT = {30: 0.56, 90: 0.5, 150: 0.4}   # the distance of the label of the angle from the middle of the box

ALT = ("Three panels, each with a box on a level floor and an open arrow under the floor pointing to the right. A "
       "solid arrow marked F starts at the middle of the box, and a dotted line runs to the right from the same "
       "point. (a) Positive work: the force points up to the right, at 30 degrees to the dotted line. (b) Zero "
       "work: the force points straight up, at 90 degrees. (c) Negative work: the force points up to the left, at "
       "150 degrees.")


def scene(c, t):
    ph.ground(c, -0.75, 0.85, 0.0)
    ctr = (0.0, BH / 2)
    ph.block(c, ctr, BW, BH)
    ref = (0.68, BH / 2)
    c.path([ctr, ref], color="muted", width=style.CONSTR, dash="dotted")
    tip = ph.force(c, ctr, F * unit(t), kind="push")
    c.label(tuple(tip), "F", pos={30: "right", 90: "above", 150: "left"}[t], gap=2)
    angle_mark(c, ctr, ref, tip, rf"{t}^\circ", r=12 if t == 30 else 10, at=AT[t])
    open_arrow(c, (-0.4, -0.3), (0.6, -0.3), w=0.03, head=0.12)


@figure("s15-02-signs", size=(5.1, 1.7), panels=3, alt=ALT)
def signs(a, b, c):
    for k, (cv, words) in enumerate(zip((a, b, c), ("positive work", "zero work", "negative work"), strict=True)):
        cv.caption = words
        scene(cv, ANGLES[k])
