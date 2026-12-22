"""B1, Chapter 1, fig:kck-exr-reverse, for exr:kck-reverse-swing. The flow round a cricket ball at a high speed, seen
from above, drawn, not computed: the air comes from the left and the seam is tilted toward the upper side, as in
fig:kck-cricket. Here the flow leaves the seam side (above) earlier than the smooth side (below), and the wake is
turned toward the seam side. The angles of the two dots, 95 and 115 degrees from the front, are chosen for the
drawing. No force is drawn: the exercise asks for its direction."""

import math

from phb.figlib import figure

R, TILT = 0.5, 20.0                              # inches; the tilt of the seam from the flight line, degrees


def sep(phi, side):
    return (-R * math.cos(math.radians(phi)), side * R * math.sin(math.radians(phi)))


ALT = ("A ball seen from above, with the air coming from the left. A seam line crosses the ball, tilted so that its "
       "front end points toward the upper side, marked seam side; the lower side is marked smooth side. The flow "
       "leaves the upper side at a dot a little behind the widest point of the ball, and the lower side at a dot "
       "farther back. The shaded wake behind the ball is turned upward, toward the seam side.")


@figure("b1-01-exr-reverse", size=(3.4, 2.2), alt=ALT)
def reverse(c):
    top, bot = sep(95, 1), sep(115, -1)
    x1, drop = 1.9, -0.35
    up = [(top[0] + (x1 - top[0]) * t, top[1] - drop * t - 0.05 * t) for t in [k / 20 for k in range(21)]]
    low = [(bot[0] + (x1 - bot[0]) * t, bot[1] - drop * t + 0.05 * t) for t in [k / 20 for k in range(21)]]
    c.region(up + low[::-1], color="muted", k=0.78)
    c.circle((0, 0), R, color="ink", fill="white")
    for p in (up, low):
        c.path(p, color="muted", width=0.6)
    t = math.radians(TILT)
    c.segment((R * math.cos(t), -R * math.sin(t)), (-R * math.cos(t), R * math.sin(t)), color="ink", width=1.6)
    for p in (top, bot):
        c.point(p, color="accent", r=2.4)
    c.arrow((-1.75, 0.0), (-1.05, 0.0), label=r"\text{air}", pos="above")
    c.text((-0.9, 0.85), "seam side", pos="above")
    c.text((-0.9, -0.85), "smooth side", pos="below")
    c.view(-1.9, 1.95, -1.3, 1.3)
