"""B1, Chapter 1, fig:kck-magnus-flow. A ball with backspin in a stream of air, in the frame of the ball, drawn, not
computed. The ball moves to the right, so the air comes from the right. With backspin the top surface moves to the
left, with the air, and the flow leaves it late (here 125 degrees from the front); the bottom surface moves against
the air, and the flow leaves it early (80 degrees). The wake is turned down, and the force on the ball points up. The
angles are a sketch, not data."""

import math

from phb.figlib import WIDE, figure

R = 0.45
TOP, BOT = 125, 80                       # degrees from the front (the right side), over the top and under the bottom
PT = (R * math.cos(math.radians(TOP)), R * math.sin(math.radians(TOP)))
PB = (R * math.cos(math.radians(BOT)), -R * math.sin(math.radians(BOT)))
TILT = math.radians(-22)                 # the wake turns down by this angle

ALT = ("A ball in a stream of air that comes from the right. A curved arrow round the ball shows backspin: the top "
       "of the ball moves to the left. The flow leaves the top of the ball far round on the back and leaves the "
       "bottom early, near the lowest point, so the shaded wake behind the ball points down and to the left. An "
       "arrow up from the ball is the Magnus force.")


def wake_edge(p, n=20, length=1.5):
    return [(p[0] - length * t * math.cos(TILT), p[1] + length * t * math.sin(TILT)) for t in
            [k / n for k in range(n + 1)]]


@figure("b1-01-magnus-flow", size=(WIDE, 2.2), alt=ALT)
def magnus_flow(c):
    top, bot = wake_edge(PT), wake_edge(PB, length=1.3)
    c.region(top + bot[::-1], color="muted", k=0.78)
    for p in (top, bot):
        c.path(p, color="muted", width=0.6)
    c.circle((0, 0), R, color="ink", fill="white")
    for p in (PT, PB):
        c.point(p, color="ink", r=2.0)
    c.arc((0, 0), R + 0.12, 40, 140, color="ink", arrow="->")
    c.label(((R + 0.12) * math.cos(math.radians(140)), (R + 0.12) * math.sin(math.radians(140))), r"\omega",
            pos="above left")
    for h in (0.8, 0.0, -0.8):
        c.arrow((2.0, h), (1.3, h), color="ink")
    c.text((1.65, 0.8), "air", pos="above")
    c.text((-1.2, -0.55), "wake", pos="below")
    c.arrow((0, R), (0, R + 0.8), color="accent", label=r"\vec F_\mathrm{M}", pos="right")
