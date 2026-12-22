"""B1, Chapter 1, fig:kck-cricket. Conventional swing of a cricket ball seen from above, drawn, not computed, after
the description of Grimshaw et al. (2024): the air comes from the left, the seam is tilted toward the upper side,
the boundary layer leaves the smooth side (below) at about 80 degrees from the front and the seam side (above) at
about 120 degrees. The wake behind the ball is a shaded region turned toward the smooth side, and the swing force
points toward the seam side."""

import math

from phb.figlib import figure

R, TILT = 0.5, 20.0                              # inches; the tilt of the seam from the flight line, degrees


def sep(phi, side):
    return (-R * math.cos(math.radians(phi)), side * R * math.sin(math.radians(phi)))


ALT = ("A ball seen from above, with the air coming from the left. A seam line crosses the ball, tilted so that its "
       "front end points toward the upper side, marked seam side; the lower side is marked smooth side. The flow "
       "leaves the lower side at a dot 80 degrees from the front and the upper side at a dot 120 degrees from the "
       "front. The shaded wake behind the ball is turned downward, toward the smooth side. An arrow from the top "
       "of the ball points up, toward the seam side, and is marked swing force.")


@figure("b1-01-cricket", size=(3.4, 2.2), alt=ALT)
def cricket(c):
    top, bot = sep(120, 1), sep(80, -1)
    x1, drop = 1.9, 0.35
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
    c.segment((0, 0), (-R, 0), color="muted", width=0.4)
    c.segment((0, 0), top, color="muted", width=0.4)
    c.segment((0, 0), bot, color="muted", width=0.4)
    c.angle((0, 0), top, (-1, 0), label=r"120^\circ", r=11)
    c.angle((0, 0), (-1, 0), bot, label=r"80^\circ", r=11)
    c.arrow((-1.75, 0.0), (-1.05, 0.0), label=r"\text{air}", pos="above")
    c.arrow((0.0, R), (0.0, R + 0.6), color="accent", label=r"\text{swing force}", pos="right")
    c.text((-0.9, 0.85), "seam side", pos="above")
    c.text((-0.9, -0.85), "smooth side", pos="below")
    c.view(-1.9, 1.95, -1.3, 1.3)
