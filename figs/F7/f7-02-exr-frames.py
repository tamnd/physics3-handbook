"""F7, Chapter 2, fig:exr-nas-frames, exr:nas-frames. Tycho's frame at one moment, not to scale with any date: the
Earth at the origin, the Sun on a circle of radius 1 au about it (here at 35 degrees), and Mars on a circle of
radius 1.52 au about the Sun (here at 100 degrees from the Sun). The arrow from the Earth to Mars is r_P - r_E."""

import math

from phb.figlib import figure

RS, RM = 1.0, 1.52
SUN = (RS * math.cos(math.radians(35)), RS * math.sin(math.radians(35)))
MARS = (SUN[0] + RM * math.cos(math.radians(100)), SUN[1] + RM * math.sin(math.radians(100)))


def on(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


assert abs(RM - RS) < RS < RM + RS and RM > RS   # the circles cross, and the circle of Mars encloses the Earth

ALT = ("A point marked Earth at the centre. A circle of radius 1 around it is labelled the Sun's circle, with a point "
       "marked Sun on it. A larger circle of radius 1.52 centred on the Sun is labelled the circle of Mars, with a "
       "point marked Mars on it. The circle of Mars crosses the Sun's circle at two points and encloses the Earth. An "
       "arrow from the Earth to Mars is labelled r_P minus r_E.")


@figure("f7-02-exr-frames", size=(3.2, 3.0), alt=ALT)
def exr_frames(c):
    c.view(-1.2, 2.75, -1.35, SUN[1] + RM + 0.15)
    c.circle((0, 0), RS, color="ink", width=0.7)
    c.circle(SUN, RM, color="ink", width=0.7, dash="dashed")
    c.text(on((0, 0), RS, 250), "the Sun's circle", pos="below", gap=3)
    c.text(on(SUN, RM, 300), "the circle of Mars", pos="below right", gap=2)
    c.arrow((0, 0), MARS, color="accent", width=1.0, label=r"\mathbf{r}_\mathrm{P} - \mathbf{r}_\mathrm{E}",
            pos="left", at=0.55)
    c.point((0, 0), r=2.0)
    c.text((0, 0), "Earth", pos="below", gap=3)
    c.point(SUN, r=2.4)
    c.text(SUN, "Sun", pos="right", gap=3)
    c.point(MARS, r=2.0)
    c.text(MARS, "Mars", pos="above right", gap=2)
