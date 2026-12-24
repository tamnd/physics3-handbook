"""B1, Chapter 10, fig:col-opening, the opening of the chapter (index). A double rainbow as the observer sees it,
drawn in degrees of the sky: x is the angle to the side, y the height above the horizon. The Sun is 15 degrees up
behind the observer, so the antisolar point, where the shadow of the head falls, is 15 degrees below the horizon.
The primary bow is a band about it from 40.6 to 42.4 degrees (violet inside, red outside), the secondary bow from
50.4 to 53.6 degrees (red inside, violet outside); the dark band of Alexander lies between them. Only the parts above
the horizon are drawn. Made from the geometry, not from a photograph."""

import math

from phb.figlib import figure

ALT = ("A view of the sky above a horizontal line labelled horizon. Below the line, in the middle, a small dark "
       "head shape is labelled shadow of your head, antisolar point. Two arcs of circles centred on it rise above "
       "the horizon. The inner arc is a wide band labelled 42° with red on its outer edge and violet on its inner "
       "edge. The outer, thinner arc is labelled 51° with red on its inner edge and violet on its outer edge. The "
       "sky between the two arcs is shaded darker and labelled dark band. Arrows from the antisolar point reach "
       "each arc. A note says the Sun is behind you, 15° up.")

SUN = 15.0
O = (0.0, -SUN)


def arc(r, n=120):
    a0 = math.degrees(math.asin(SUN / r))
    return [(r * math.cos(math.radians(a)), -SUN + r * math.sin(math.radians(a)))
            for a in (a0 + (180 - 2 * a0) * k / n for k in range(n + 1))]


@figure("b1-10-opening", size=(5.2, 2.9), alt=ALT)
def opening(c):
    c.region(arc(51.0) + arc(42.4)[::-1], color="muted", k=0.7)
    c.region(arc(42.4) + arc(40.6)[::-1], color="accent", k=0.6)
    c.region(arc(53.6) + arc(50.4)[::-1], color="accent", k=0.75)
    c.segment((-62, 0), (62, 0), color="ink", width=1.0)
    c.text((60, 0), "horizon", pos="below left")
    c.circle(O, 2.2, color="ink", fill="ink")
    c.text((O[0] + 3, O[1]), "shadow of your head, antisolar point", pos="right")
    a42 = math.radians(120)
    c.arrow(O, (40.6 * math.cos(a42), -SUN + 40.6 * math.sin(a42)), color="ink", width=0.8)
    c.label((21 * math.cos(a42), -SUN + 21 * math.sin(a42)), r"42^\circ", pos="left", halo=True)
    a51 = math.radians(62)
    c.arrow(O, (50.4 * math.cos(a51), -SUN + 50.4 * math.sin(a51)), color="ink", width=0.8)
    c.label((30 * math.cos(a51), -SUN + 30 * math.sin(a51)), r"51^\circ", pos="right", halo=True)
    c.text((0, -SUN + 46.5), "dark band", pos="center", halo=True)
    for r, a, word in ((46.5, 140, "red"), (36.0, 140, "violet"), (46.5, 35, "red"), (57.5, 35, "violet")):
        p = (r * math.cos(math.radians(a)), -SUN + r * math.sin(math.radians(a)))
        c.text(p, word, pos="center", halo=True)
    c.text((-62, -6), "the Sun is behind you, 15° up", pos="right")
    c.view(-64, 64, -20, 40)
