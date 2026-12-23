"""B1, Chapter 8, fig:srf-tea-cup, Section 5 (tea leaves), the still picture of interactive/srf-tea-cup. A stirred
cup of radius R = 4.0 cm with tea of mean depth H = 6.0 cm, cut through its axis, in cm. The water turns round the
axis (out of the page on the left, into it on the right). Its surface is the paraboloid with the mean depth H and a
dip Delta z at the centre (eq:srf-dip), drawn 1.2 cm deep instead of 3.22 mm. The slow layer of thickness delta at
the bottom (eq:srf-layer), drawn 0.6 cm thick instead of 0.40 mm, flows inwards; the water rises at the centre,
flows outwards near the top and sinks along the wall, in each half of the cut. The leaves lie in a heap at the
centre of the bottom."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import G

ALT = ("A cup cut through its middle, with a dashed vertical axis. The shaded water has a surface that dips in the "
       "middle; a dotted line marks the level at the wall, and a double arrow near the axis between the lowest "
       "point of the surface and this line is labelled Δz. A darker layer on the bottom is marked δ by a double "
       "arrow outside the right wall. In each half, four arrows form a loop: inwards along the bottom layer, up "
       "beside the axis, outwards under the surface and down along the wall. A circle with a dot on the left and "
       "a circle with a cross on the right show the water turning round the axis. A small heap of dark leaves "
       "lies at the centre of the bottom, labelled leaves below the cup.")

R, H = 4.0, 6.0                       # cm
OMEGA = 6.28
DZ = OMEGA ** 2 * (R / 100) ** 2 / (2 * G)
assert round(DZ * 1000, 2) == 3.22 and round((1.00e-6 / OMEGA) ** 0.5 * 1000, 2) == 0.40
DIP, DL = 1.2, 0.6                    # the dip and the layer as drawn, not to scale
WALL = 7.3


def surf(r):
    """The height of the surface at the radius r: mean depth H, dip DIP from the centre to the wall."""
    return H - DIP / 2 + DIP * (r / R) ** 2


@figure("b1-08-tea-cup", size=(4.2, 3.2), alt=ALT)
def tea_cup(c):
    top = [(-R + 2 * R * k / 80, surf(-R + 2 * R * k / 80)) for k in range(81)]
    c.region([(-R, 0), (R, 0)] + top[::-1], color="accent", k=0.85)
    c.region([(-R, 0), (R, 0), (R, DL), (-R, DL)], color="accent", k=0.65)
    c.segment((-R, DL), (R, DL), color="accent", width=0.5, dash="dashed")
    c.curve(top, color="accent", width=1.0)
    c.path([(-R, WALL), (-R, 0), (R, 0), (R, WALL)], color="ink", width=1.6)
    c.segment((0, 0), (0, WALL + 0.2), color="muted", width=0.5, dash="dashed")
    for s in (-1, 1):
        c.arrow((s * 3.3, DL / 2), (s * 0.75, DL / 2), color="accent", width=1.1)
        c.arrow((s * 0.5, 1.0), (s * 0.5, 4.2), color="accent", width=1.1)
        c.arrow((s * 0.85, 4.75), (s * 3.15, 4.75), color="accent", width=1.1)
        c.arrow((s * 3.55, 4.3), (s * 3.55, 1.0), color="accent", width=1.1)
    for s, mark in ((-1, "dot"), (1, "cross")):
        p = (s * 2.0, 2.7)
        c.circle(p, 0.3, color="ink", width=0.8, fill="white")
        if mark == "dot":
            c.point(p, color="ink", r=1.5)
        else:
            c.segment((p[0] - 0.21, p[1] - 0.21), (p[0] + 0.21, p[1] + 0.21), color="ink", width=0.8)
            c.segment((p[0] - 0.21, p[1] + 0.21), (p[0] + 0.21, p[1] - 0.21), color="ink", width=0.8)
    for x, y in ((-0.3, 0.1), (0.0, 0.1), (0.3, 0.1), (-0.15, 0.25), (0.15, 0.25)):
        c.polygon([(x - 0.17, y), (x, y + 0.08), (x + 0.17, y), (x, y - 0.08)], fill="ink", color="ink", width=0.4)
    c.text((0, 0), "leaves", pos="below")
    c.segment((0, surf(R)), (R, surf(R)), color="muted", width=0.6, dash="dotted")
    ph.dimension(c, (0.3, surf(0.3)), (0.3, surf(R)), None, ext=False)
    c.label((0.3, (surf(0) + surf(R)) / 2), r"\Delta z", pos="right")
    ph.dimension(c, (R + 0.55, 0), (R + 0.55, DL), None, ext=False)
    c.segment((R, DL), (R + 0.75, DL), color="muted", width=0.4)
    c.label((R + 0.55, DL / 2), r"\delta", pos="right")
    c.view(-R - 0.5, R + 1.4, -0.75, WALL + 0.3)
