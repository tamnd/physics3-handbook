"""M1, Chapter 1, fig:axis-and-origin. One car on one road, described from two origins.

In (a) the origin is at the lamp post and the car is at x = 30 m. In (b) the origin is at the bus stop, 50 m to the
right of the post, and the same car is at x = -20 m. The axis points to the right in both panels.
"""

from phb.figlib import FULL, figure, style

CAR = 30.0
STOP = 50.0
assert CAR - STOP == -20.0


def car(c, x, y=0.0):
    """A side view of a small car with its centre at x, wheels on the line y."""
    c.polygon([(x - 6, y + 1.5), (x + 6, y + 1.5), (x + 6, y + 4.5), (x + 3, y + 4.5), (x + 1.5, y + 7),
               (x - 4, y + 7), (x - 5.5, y + 4.5), (x - 6, y + 4.5)], fill="accent!25", color="accent",
              width=style.VECTOR)
    for w in (x - 3.5, x + 3.5):
        c.circle((w, y + 1.5), 1.5, color="ink", width=style.CTRL, fill="white")
    c.point((x, y), color="accent", r=1.6)


def road(c, origin, label, where="above right"):
    c.segment((-12, 0), (78, 0), color="muted", width=style.CONSTR)
    # the lamp post at 0 and the bus stop at 50
    c.segment((0, 0), (0, 14), color="ink", width=style.VECTOR)
    c.segment((0, 14), (3, 14), color="ink", width=style.VECTOR)
    c.polygon([(STOP - 2, 0), (STOP - 2, 9), (STOP + 2, 9), (STOP + 2, 0)], fill="light", color="muted",
              width=style.CTRL)
    car(c, CAR)
    y = -6
    c.arrow((-12, y), (80, y), color="ink", width=style.AXIS)
    c.label((80, y), "x", pos="below left", gap=2)
    for k in range(-1, 8):
        xx = 10 * k
        c.tick((xx, y), (0, 1))
        c.label((xx, y), f"{xx - origin:g}", pos="below", size="footnotesize", gap=2.6)
    c.point((origin, y), color="ink", r=2.0)
    c.label((origin, y), "O", pos="above right", size="footnotesize")
    c.helper((CAR, 0), (CAR, y))
    c.label((CAR, y), label, pos=where, color="accent", size="footnotesize")
    c.text((78, y - 7), "m", pos="center", size="footnotesize")


ALT = ("Two copies of a road with a lamp post, a car and a bus stop. Under each road is an x axis in metres. In the "
       "top copy the zero of the axis is at the lamp post and the car is at 30 m. In the bottom copy the zero is at "
       "the bus stop and the car is at minus 20 m.")


@figure("m1-01-axis-and-origin", size=(FULL, 2.6), panels=2, cols=1, alt=ALT)
def axis_and_origin(a, b):
    road(a, 0.0, "x = 30\\,\\mathrm{m}")
    a.caption = "origin at the lamp post"
    road(b, STOP, "x = -20\\,\\mathrm{m}", "above left")
    b.caption = "origin at the bus stop"
