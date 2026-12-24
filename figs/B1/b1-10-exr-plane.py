"""B1, Chapter 10, fig:col-exr-plane, exr:col-bow-plane. A section through the vertical line under a plane 1.0 km
above the flat top of a cloud, with the Sun overhead. The lines from the eye at 42.1 degrees from straight down meet
the cloud top at r = 1.0 tan(42.1) = 0.90 km on each side; the shadow of the plane falls at the centre."""

import math

from phb.figlib import figure

ALT = ("A side view. A horizontal line near the bottom is the top of a cloud, with the cloud shaded below it. A "
       "point 1.0 kilometre above it, marked by a vertical double arrow, is labelled eye in the plane. Arrows "
       "labelled sunlight come straight down. A dashed line goes straight down from the eye to the cloud top, "
       "where the point is labelled shadow. Two lines from the eye slant down to the cloud top on either side, "
       "each at 42° from the dashed line, and meet it at two dots. A double arrow along the cloud top from the "
       "shadow to the right dot is labelled r.")

H, ANG = 1.0, 42.1
R = H * math.tan(math.radians(ANG))
assert round(R, 2) == 0.90
EYE = (0.0, H)


@figure("b1-10-exr-plane", size=(4.0, 2.6), alt=ALT)
def exr_plane(c):
    c.region([(-1.7, 0), (1.7, 0), (1.7, -0.25), (-1.7, -0.25)], color="muted", k=0.8)
    c.segment((-1.7, 0), (1.7, 0), color="ink", width=1.0)
    c.text((1.7, -0.12), "cloud", pos="left")
    for x in (-1.45, 1.45):
        c.arrow((x, 1.35), (x, 0.75), color="accent", width=0.8)
    c.text((1.45, 1.35), "sunlight", pos="left")
    c.point(EYE, r=2.6)
    c.text(EYE, "eye in the plane", pos="above")
    c.segment(EYE, (0, 0), color="muted", width=0.6, dash="dashed")
    c.point((0, 0), r=1.8)
    c.text((0, 0), "shadow", pos="below", halo=True)
    for s in (-1, 1):
        c.segment(EYE, (s * R, 0), color="accent", width=1.1)
        c.point((s * R, 0), r=2.0, color="accent")
    c.angle(EYE, (0, 0), (R, 0), label=r"42^\circ", r=34)
    c.path([(0, 0.08), (R, 0.08)], color="ink", width=0.6, arrow="<->")
    c.label((R / 2, 0.08), "r", pos="above")
    c.path([(-1.15, 0), (-1.15, H)], color="ink", width=0.6, arrow="<->")
    c.label((-1.15, H / 2), r"1.0\,\mathrm{km}", pos="left")
    c.view(-1.75, 1.75, -0.45, 1.5)
