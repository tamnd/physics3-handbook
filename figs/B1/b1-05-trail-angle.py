"""B1, Chapter 5, fig:bik-trail-angle, Section 3 (steering geometry). The trail c = (r cos(theta) - d) / sin(theta)
of eq:bik-trail against the head angle, for r = 0.34 m and the fork offsets 35, 45 and 55 mm. The dot is the road
bicycle of ex:bik-trail, 73 degrees and 45 mm, with c = 56.9 mm. Below the dashed line at zero the trail is
negative. The asserts check the dot and the slope of about 6 mm per degree near 73 degrees."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

R = 340.0                                   # mm
OFFSETS = (35, 45, 55)
COLS = ("series1", "series2", "series3")


def trail(deg: float, d: float) -> float:
    t = math.radians(deg)
    return (R * math.cos(t) - d) / math.sin(t)


assert round(trail(73, 45), 1) == 56.9
assert 5.5 < trail(72.5, 45) - trail(73.5, 45) < 6.5
assert trail(90, 35) < 0 and trail(85, 55) < 0

ALT = ("A graph of the trail in millimetres, from minus 60 to 150, against the head angle in degrees, from 60 to "
       "90. Three curves fall from left to right, labelled d equals 35, 45 and 55 millimetres; the curve for 35 "
       "millimetres is highest. They fall from about 130 to 155 millimetres at 60 degrees to minus 35 to minus "
       "55 millimetres at 90 degrees, and cross a dashed horizontal line at zero between about 80.7 and 84.1 degrees. "
       "A dot on the middle curve marks 73 degrees and about 57 millimetres.")


@figure("b1-05-trail-angle", size=(4.0, 2.6), aspect="auto", alt=ALT)
def trail_angle(c):
    ph.plot_frame(c, 60, 90, -60, 150, x=r"\theta", xunit=r"^\circ", y="c", yunit="mm",
                  xticks=[60, 65, 70, 75, 80, 85, 90], yticks=[-50, 0, 50, 100, 150])
    c.path([(60, 0), (90, 0)], color="ink", width=0.8, dash="dashed")
    for d, col in zip(OFFSETS, COLS):
        pts = [(60 + k / 10, trail(60 + k / 10, d)) for k in range(301)]
        c.curve(pts, color=col)
        lab = rf"d = {d}\ \mathrm{{mm}}"
        if d == 35:
            c.label(pts[60], lab, pos="above right", color=col)
        elif d == 55:
            c.label(pts[60], lab, pos="below left", color=col)
        else:
            c.segment(pts[190], (84, 70), color="muted", width=0.5)
            c.label((84, 70), lab, pos="above", color=col)
    c.point((73, trail(73, 45)), color="ink", r=2.4)
