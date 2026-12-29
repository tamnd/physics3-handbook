"""F7, Chapter 2, fig:exr-nas-parallax, exr:nas-upper-air. The daily parallax: the Earth of radius R about its centre
O, an observer on the surface, and a body B at the distance d from O. The angle pi at B between the line from O and
the line from the observer is the parallax; z is the zenith angle of B for the observer, counted from the vertical
through the observer. Drawn with d = 3.4 R, not to scale."""

import math

from phb.figlib import figure

O, OBS, B = (0.0, 0.0), (0.0, 1.0), (3.0, 1.6)


def beyond(p, q, k=1.5):
    return (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1]))


PI = math.degrees(math.atan2(B[1], B[0]) - math.atan2(B[1] - OBS[1], B[0] - OBS[0]))
assert 15 < PI < 18

ALT = ("A circle for the Earth with its centre O and an observer at a point on its surface. A dashed line from O and "
       "a solid line from the observer both go to a body B outside the circle and continue to the right towards "
       "distant stars. The angle at B between the two lines is marked pi. The angle at the observer between the "
       "vertical through the observer and the line to B is marked z. The distance from O to B is marked d and the "
       "radius R.")


@figure("f7-02-exr-parallax", size=(3.2, 2.2), alt=ALT)
def exr_parallax(c):
    c.view(-1.2, 4.7, -1.15, 2.6)
    c.circle(O, 1.0, color="ink", width=0.8)
    far_o, far_obs = beyond(O, B), beyond(OBS, B)
    c.segment(O, far_o, color="ink", width=0.7, dash="dashed")
    c.segment(OBS, far_obs, color="accent", width=1.0)
    c.segment(O, OBS, color="ink", width=0.6)
    c.segment(OBS, (0, 2.3), color="muted", width=0.5)
    c.angle(B, far_obs, far_o, label=r"\pi", r=22)
    c.angle(OBS, B, (0, 2.3), label="z", r=13)
    c.label((1.5, 0.8), "d", pos="below right", gap=2)
    c.label((0, 0.5), "R", pos="left", gap=2)
    c.point(O, r=1.8)
    c.label(O, "O", pos="below", gap=2)
    c.point(OBS, color="accent", r=1.8)
    c.text(OBS, "observer", pos="above left", gap=3)
    c.point(B, r=2.2)
    c.label(B, "B", pos="above", gap=3)
