"""S15, Chapter 10, fig:rot-opening (the opening). Three things that turn about an axis, side by side: a drill seen
from the side, with a curved arrow round its bit; the drum of a washing machine seen through the door, with its axis
end on; a bicycle wheel seen from the side, turning clockwise as it rolls to the right. Under each, its name and a
typical number of turns in a minute (_s15_10a.DRILL_RPM, DRUM_RPM and BIKE_RPM, about 200 at 25 km/h).
"""

import math

from _s15_10a import BIKE_RPM, DRILL_RPM, DRUM_RPM, axis_mark, turn_arrow, wheel

from phb.figlib import figure, style

Y_NAME, Y_RATE = 0.13, -0.09       # the two lines of words under each object
X_DRILL, X_DRUM, X_BIKE = 0.85, 2.95, 5.0
BIKE = (X_BIKE, 0.92)
DRUM = (X_DRUM, 0.82)

ALT = ("Three objects in a row. On the left, a drill seen from the side, with a handle, a body and a bit that points "
       "right; a curved arrow goes round the bit. The words under it read drill, 1500 turns/min. In the middle, a "
       "washing machine seen from the front, with a round door and the drum behind it; a curved arrow turns round "
       "the centre of the drum, marked by a small circle with a dot. The words under it read washing machine drum, "
       "1200 turns/min. On the right, a bicycle wheel with spokes, its axle marked at the centre, and a curved arrow "
       "over the top that turns clockwise. The words under it read bicycle wheel, 200 turns/min.")


def drill(c, x):
    """A cordless drill seen from the side, its bit pointing right along the line y = 1.1."""
    c.rounded_rect(x - 0.62, 0.98, x + 0.22, 1.24, 0.08, color="ink", width=style.VECTOR, fill="light")
    c.polygon([(x - 0.42, 0.98), (x - 0.16, 0.98), (x - 0.24, 0.42), (x - 0.48, 0.42)], color="ink",
              width=style.VECTOR, fill="light")
    c.rounded_rect(x - 0.62, 0.24, x - 0.04, 0.42, 0.03, color="ink", width=style.VECTOR, fill="light")
    c.polygon([(x + 0.22, 1.02), (x + 0.42, 1.06), (x + 0.42, 1.16), (x + 0.22, 1.20)], color="ink",
              width=style.VECTOR, fill="white")
    c.segment((x + 0.42, 1.11), (x + 0.86, 1.11), color="ink", width=style.CURVE)
    pts = [(x + 0.64 + 0.06 * math.cos(math.radians(t)), 1.11 + 0.17 * math.sin(math.radians(t)))
           for t in range(110, 395, 5)]
    c.path(pts, color="accent", width=style.VECTOR, arrow="->", smooth=True)


def drum(c, p):
    """A washing machine seen from the front: the cabinet, the round door and the drum, its axis end on."""
    x, y = p
    c.rounded_rect(x - 0.66, y - 0.62, x + 0.66, y + 0.82, 0.05, color="ink", width=style.VECTOR, fill="light")
    c.segment((x - 0.66, y + 0.6), (x + 0.66, y + 0.6), color="ink", width=style.VECTOR)
    c.circle((x + 0.48, y + 0.71), 0.05, color="ink", width=style.VECTOR, fill="white")
    c.circle(p, 0.47, color="ink", width=style.CURVE, fill="white")
    c.circle(p, 0.38, color="ink", width=style.VECTOR)
    for a in (90, 210, 330):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((x + 0.31 * u[0], y + 0.31 * u[1]), (x + 0.38 * u[0], y + 0.38 * u[1]), color="ink",
                  width=style.CURVE)
    turn_arrow(c, p, 0.2, 20, 290, color="accent")
    axis_mark(c, p, 0.035)


def words(c, x, name, rate):
    c.text((x, Y_NAME), name, pos="below")
    c.text((x, Y_RATE), f"{rate:.0f} turns/min", pos="below")


@figure("s15-10-opening", size=(4.75, 1.85), alt=ALT)
def opening(c):
    drill(c, X_DRILL - 0.1)
    drum(c, DRUM)
    wheel(c, BIKE, 0.7, spokes=16)
    c.arc(BIKE, 0.82, 35, 145, arrow="<-", color="accent", width=style.VECTOR)
    words(c, X_DRILL, "drill", DRILL_RPM)
    words(c, X_DRUM, "washing machine drum", DRUM_RPM)
    words(c, X_BIKE, "bicycle wheel", round(BIKE_RPM, -2))
