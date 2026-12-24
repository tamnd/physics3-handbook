"""S15, Chapter 3, fig:kpe-lab-setup (lab:kpe-fall, sec:kpe-fall-lab). The set-up of the lab seen from the side,
not to scale: a metre stick stands upright on the floor against a wall, with a tape mark on the wall 2.00 m above
the floor. A hand holds the tennis ball at the mark, in front of the stick, and the ball falls along a dashed path
onto a cushion on the floor. On the right, a phone on a stack of books films the drop from about 3 m away; two thin
dashed lines show its view, from the floor to above the mark.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.07          # the ball, drawn large
XB = 0.32         # the path of the ball
XP = 3.0          # the phone
YP = 1.05         # the height of the phone

ALT = ("A side view, not to scale. On the left a hatched wall rises from a hatched floor. A metre stick stands "
       "upright on the floor against the wall, marked 0.5 and 1 metres. Higher up, a short tape mark on the wall "
       "is labelled 2.00 m. A hand holds a ball level with the mark, a little in front of the stick, and a dashed "
       "line runs from the ball down to a cushion on the floor. On the right a phone stands on a stack of books, "
       "about 3 m away, with two thin dashed lines from it to the floor and to above the mark. Labels name the wall, "
       "the metre stick, the cushion, the phone and the books.")


@figure("s15-03-lab-setup", size=(4.6, 2.9), alt=ALT)
def lab_setup(c):
    ph.ground(c, -0.3, XP + 0.5, 0.0)
    ph.wall(c, 0.0, 0.0, 2.45, side="left")
    # the metre stick against the wall
    c.path([(0.0, 0.0), (0.07, 0.0), (0.07, 1.0), (0.0, 1.0)], color="ink", width=style.CTRL, closed=True,
           fill="series2!12")
    for i in range(11):
        y = 0.1 * i
        c.path([(0.07, y), (0.07 - (0.045 if i % 5 == 0 else 0.025), y)], color="ink", width=style.CONSTR)
    for y, t in ((0.5, "0.5"), (1.0, "1")):
        c.label((0.07, y), t, pos="right", gap=2)
    c.text((-0.3, 0.55), "metre stick", pos="left")
    # the tape mark at 2.00 m
    c.path([(0.0, 2.0), (0.12, 2.0)], color="ink", width=style.CURVE)
    c.text((-0.3, 2.0), "2.00 m mark", pos="left")
    c.text((-0.3, 2.3), "wall", pos="left")
    # the cushion and the ball
    c.rounded_rect(0.12, 0.0, 0.62, 0.14, 0.05, color="ink", width=style.CTRL, fill="muted!35")
    c.text((0.62, 0.07), "cushion", pos="right")
    c.path([(XB, 2.0 - R), (XB, 0.14)], color="muted", width=style.CONSTR, dash="dashed")
    ph.ball(c, (XB, 2.0), r=R, fill="series2", k=0.55)
    c.path([(XB + R + 0.01, 2.05), (XB + 0.30, 2.26)], color="ink", width=style.CURVE)
    c.text((XB + 0.30, 2.26), "hand", pos="right")
    # the phone on the books
    for j in range(4):
        y = 0.24 * j
        c.path([(XP - 0.22, y), (XP + 0.22, y), (XP + 0.22, y + 0.22), (XP - 0.22, y + 0.22)], color="ink",
               width=style.CTRL, closed=True, fill="series1!20")
    c.text((XP + 0.25, 0.45), "books", pos="right")
    c.path([(XP - 0.03, 0.96), (XP + 0.03, 0.96), (XP + 0.03, YP + 0.12), (XP - 0.03, YP + 0.12)], color="ink",
           width=style.CTRL, closed=True, fill="ink")
    c.text((XP + 0.08, YP + 0.08), "phone", pos="right")
    for yy in (0.0, 2.35):
        c.path([(XP - 0.04, YP), (0.45, yy + (YP - yy) * 0.45 / XP)], color="muted", width=style.CONSTR,
               dash="dashed")
    c.text((1.6, -0.34), "not to scale", pos="center")
