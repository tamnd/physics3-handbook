"""R1, Chapter 4, fig:lrt-steps and der:lrt-boost. The three conditions of the derivation, each in two frames.

(a) The origin O' of S' moves along S: it is at x = vt, so x' = 0 there.
(b) In S' the origin O of S moves backward: it is at x' = -vt', so x = 0 there.
(c) A flash at the common origin at the time zero: its front is at x = ct in S and at x' = ct' in S'.
In each panel the lower axis belongs to the frame at rest in the drawing. Not to scale.
"""

from _r1_04 import axis, lamp

from phb.figlib import FULL, figure, style

ALT = ("Three panels side by side, each with two horizontal axes. In the first, the axis x of S is below and the "
       "axis x prime of S prime above it. The origin O prime moves to the right at v, and a dashed line drops from it "
       "to the place x equal to v t on the axis of S. In the second, S prime is below and S above. The origin O moves "
       "to the left at v, and a dashed line drops from it to x prime equal to minus v t prime. In the third, a flash "
       "at the common origin sends light to the right. The front of the light is at x equal to c t in S and at x "
       "prime equal to c t prime in S prime.")

YL, YU = 0.0, 0.95


def panel(c):
    c.view(-1.25, 1.55, -0.55, 1.5)


@figure("r1-04-steps", size=(FULL, 1.75), panels=3, cols=3, share=False, alt=ALT)
def steps(a, b, cc):
    # (a) O' seen from S
    panel(a)
    axis(a, -1.0, 1.3, YL, "x")
    axis(a, -0.3, 1.3, YU, "x'", color="accent")
    a.point((-0.8, YL), r=2.2)
    a.label((-0.8, YL), "O", pos="below", gap=3)
    a.point((0.5, YU), color="accent", r=2.2)
    a.label((0.5, YU), "O'", pos="above", color="accent", gap=3)
    a.arrow((0.6, YU + 0.22), (1.05, YU + 0.22), color="accent", width=style.VECTOR, label=r"v", pos="right")
    a.segment((0.5, YL), (0.5, YU), color="muted", width=style.CONSTR, dash="dashed")
    a.label((0.5, YL), r"x = vt", pos="below", gap=3)
    a.caption = "where O' is"
    # (b) O seen from S'
    panel(b)
    axis(b, -1.0, 1.3, YL, "x'", color="accent")
    axis(b, -1.0, 0.5, YU, "x")
    b.point((0.6, YL), color="accent", r=2.2)
    b.label((0.6, YL), "O'", pos="below", color="accent", gap=3)
    b.point((-0.5, YU), r=2.2)
    b.label((-0.5, YU), "O", pos="above", gap=3)
    b.arrow((-0.6, YU + 0.22), (-1.05, YU + 0.22), color="ink", width=style.VECTOR, label=r"v", pos="left")
    b.segment((-0.5, YL), (-0.5, YU), color="muted", width=style.CONSTR, dash="dashed")
    b.label((-0.5, YL), r"x' = -vt'", pos="below", gap=3)
    b.caption = "where O is"
    # (c) the front of a flash in both frames
    panel(cc)
    axis(cc, -1.0, 1.3, YL, "x")
    axis(cc, -1.0, 1.3, YU, "x'", color="accent")
    for y, col, lab in ((YL, "ink", r"x = ct"), (YU, "accent", r"x' = ct'")):
        lamp(cc, (-0.8, y), r=0.05)
        cc.arrow((-0.65, y + 0.18), (0.8, y + 0.18), color="accent", width=style.VECTOR, label=r"c", pos="above")
        cc.point((0.8, y), color="accent", r=2.2)
        cc.label((0.8, y), lab, pos="below", color=col, gap=3)
    cc.caption = "where the light is"
