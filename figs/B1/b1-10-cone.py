"""B1, Chapter 10, fig:col-cone, Section 4 (the colours in order), ex:col-sun-height. A side view, not to scale:
the eye of an observer 1 unit above flat ground, the Sun behind on the right at 20 degrees up. The line from the Sun
through the eye goes on down to the left at 20 degrees below the horizon toward the antisolar point (dashed below
the ground). The cone of half angle 42 degrees about this line is drawn by its two edges in the plane of the page:
the upper edge rises at 42 - 20 = 22 degrees to the curtain of rain, the top of the bow; the lower edge goes down at
62 degrees and meets the ground close to the observer, so the lower part of the cone is hidden."""

import math

from phb.figlib import figure

ALT = ("A side view of flat ground with an observer standing near the right. Parallel arrows labelled sunlight come "
       "down from the upper right at 20° above the horizontal to the eye. A dashed horizontal line through the eye "
       "is labelled horizon. A line from the eye goes on down to the left, through the ground, labelled toward the "
       "antisolar point. On the left a tall shaded band is labelled rain. A line from the eye rises at 22° to the "
       "rain and is labelled top of the bow; the angle between it and the line to the antisolar point is labelled "
       "42°. A second line at 42° on the other side of the line to the antisolar point goes steeply down and meets "
       "the ground near the observer.")

SUN, HALF = 20.0, 42.0
EYE = (0.0, 1.0)
TOP = HALF - SUN
assert TOP == 22.0


def ray(a_deg, length):
    a = math.radians(a_deg)
    return (EYE[0] + length * math.cos(a), EYE[1] + length * math.sin(a))


@figure("b1-10-cone", size=(5.2, 3.6), alt=ALT)
def cone(c):
    c.region([(-9.4, 0), (-7.6, 0), (-7.6, 6.2), (-9.4, 6.2)], color="muted", k=0.85)
    c.text((-8.5, 5.6), "rain", pos="center")
    c.segment((-9.5, 0), (3.4, 0), color="ink", width=1.0)
    c.text((3.4, 0), "ground", pos="below left")
    c.segment((-7.6, 1.0), (3.4, 1.0), color="muted", width=0.6, dash="dashed")
    c.text((-7.4, 1.0), "horizon", pos="above right")
    c.segment((0, 0), EYE, color="ink", width=1.2)
    c.point(EYE, r=2.4)
    for dy in (0.0, 0.5):
        p = (3.3, 1.0 + dy + 3.3 * math.tan(math.radians(SUN)))
        c.arrow(p, (0.35, 1.0 + dy + 0.35 * math.tan(math.radians(SUN))), color="accent", width=1.0)
    c.text((3.3, 3.2), "sunlight, 20° up", pos="above left")
    g = 1.0 / math.tan(math.radians(SUN))
    c.segment(EYE, (-g, 0), color="ink", width=0.8)
    c.segment((-g, 0), ray(180 + SUN, 6.9), color="ink", width=0.8, dash="dashed")
    c.text(ray(180 + SUN, 6.9), "toward the antisolar point", pos="below right")
    top = (-7.6, 1.0 + 7.6 * math.tan(math.radians(TOP)))
    c.segment(EYE, top, color="accent", width=1.2)
    c.point(top, r=2.4, color="accent")
    c.text(top, "top of the bow", pos="above right", halo=True)
    low = 1.0 / math.tan(math.radians(SUN + HALF))
    c.segment(EYE, (-low, 0), color="accent", width=1.2)
    c.segment((-low, 0), ray(180 + SUN + HALF, 2.6), color="accent", width=0.8, dash="dashed")
    c.angle(EYE, top, ray(180 + SUN, 1), r=46)
    c.text(ray(170, 2.1), "42°", pos="center")  # outside the arc, in the wedge above the horizon
    c.angle(EYE, top, (-1, 1.0), label=r"22^\circ", r=24)
    c.angle(EYE, (1, 1.0), ray(SUN, 1), label=r"20^\circ", r=30)
    c.angle(EYE, ray(180 + SUN, 1), ray(180 + SUN + HALF, 1), r=22)
    c.text(ray(222, 1.12), "42°", pos="center")  # outside the arc, above the ground
    c.view(-9.6, 3.5, -2.4, 6.4)
