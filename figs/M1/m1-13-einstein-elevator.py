"""M1, Chapter 13, fig:einstein-elevator. A ball let go in a closed box at rest on the Earth, and in a box that a
rocket speeds up at g far from any planet. The dots are the ball every 0.1 s, from 1.6 m above the floor, in the
frame of the box: y = 1.6 m - g t^2 / 2 in both boxes."""

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import G, ball, box, ground, person

ALT = ("Two closed boxes side by side, each with a person who has just let go of a ball. Left: the box stands on "
       "the ground of the Earth, and gravity g points down. Right: the box is far out in space, and a rocket under "
       "it speeds it up at g. In both boxes the dots of the ball, one every tenth of a second, fall to the floor in "
       "the same pattern.")

S = 1.0   # units of the drawing per metre


@figure("m1-13-einstein-elevator", size=(WIDE, 2.6), panels=2, share=True, alt=ALT)
def elevator(a, b):
    for c in (a, b):
        box(c, 0.0, 0.0, 2.2, 2.6, color="ink", fill=tint("muted", 0.94))
        person(c, 0.6, 0.0, h=1.75, arm=25)
        for k in range(6):
            t = 0.1 * k
            y = S * (1.6 - G * t * t / 2)
            if k == 0:
                ball(c, (1.2, y), 0.07)
            else:
                c.point((1.2, y), color="accent", r=1.8)
    ground(a, -0.4, 2.6, 0.0)
    a.arrow((2.7, 2.0), (2.7, 1.2), color="ink", label="\\mathbf{g}", pos="right")
    a.caption = "at rest on the Earth"
    b.polygon([(0.95, -0.45), (1.1, -0.9), (1.25, -0.45)], color="accent", fill=tint("accent", 0.7), width=style.CTRL)
    b.polygon([(0.85, 0.0), (1.35, 0.0), (1.45, -0.45), (0.75, -0.45)], color="ink", fill=tint("muted", 0.6),
              width=style.CTRL)
    b.arrow((2.7, 1.2), (2.7, 2.0), color="accent", label="\\mathbf{A}", pos="right")
    b.text((1.1, -1.2), "far from any planet", pos="center", color="mutedtext")
    b.caption = "speeding up at $g$ in space"
