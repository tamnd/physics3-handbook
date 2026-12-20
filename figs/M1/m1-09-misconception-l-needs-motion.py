"""M1, Chapter 9, fig:misconception-l-needs-motion (mis:l-needs-turning). Two pucks of the same mass and speed at the
moment each is nearest to O: one on a straight line, one on a circle of radius d about O. Both have L = d p about O."""

from phb.figlib import FULL, figure, style, tint

D = 1.2

ALT = ("Two panels. Left: a point O below a horizontal straight line, at the distance d from it. A puck on the line, "
       "straight above O, has a momentum arrow p along the line. Right: a point O at the centre of a dashed circle "
       "of radius d. A puck at the top of the circle has the same arrow p along the circle. Both panels say "
       "L = d p.")


def scene(c, circle):
    o = (0.0, 0.0)
    if circle:
        c.circle(o, D, color="muted", width=style.CTRL, dash="dashed")
    else:
        c.segment((-2.0, D), (2.0, D), color="muted", width=style.CTRL, dash="dashed")
    p = (0.0, D)
    c.helper(o, p)
    c.right_angle(p, o, (1.0, D))
    c.label((0.0, D / 2), "d", pos="left")
    c.circle(p, 0.12, color="ink", width=style.VECTOR, fill=tint("accent", 0.5))
    c.arrow((0.14, D), (1.15, D), color="accent", width=style.CURVE, label=r"\mathbf{p}", pos="above")
    c.point(o, "O", pos="below")
    c.label((0.0, -0.75), r"L = d\,p", pos="center")
    c.view(-2.1, 2.1, -1.35, 1.65)          # the same frame in both panels


@figure("m1-09-misconception-l-needs-motion", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def needs_motion(a, b):
    scene(a, False)
    a.caption = "a straight line"
    scene(b, True)
    b.caption = "a circle about $O$"

