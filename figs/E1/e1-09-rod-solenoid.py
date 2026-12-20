"""E1, Chapter 9, fig:mmt-rod-solenoid. A cut along the axis of a long solenoid with an iron rod inside. The free
current I in the wire comes out of the page above the rod and goes into the page below it (ink marks), so H inside
points to the right. The iron is magnetized along H, and its bound current flows on the surface of the rod in the
same sense as the free current (accent marks). Inside the rod the three arrows H, M and B = mu_0 (H + M) point the same
way. The lengths of the arrows are not to scale: with mu_r = 1000, M is about 1000 times H, which no drawing of this
size can show."""

from _e1_09 import into, outof

from phb.figlib import FULL, figure, style, tint

XL, XR = -3.0, 3.0
RW = 0.9          # the radius of the coil
RR = 0.55         # the radius of the rod

ALT = ("A long coil cut along its axis, with an iron rod inside. Above the rod the wires carry current out of the "
       "page, below it into the page. On the surface of the rod there is a second row of current marks in the accent "
       "colour, in the same sense: the bound current. Inside the rod three arrows point to the right: a short one, "
       "H, a long one, M, and the longest, B. A note says that the arrows are not to scale.")


@figure("e1-09-rod-solenoid", size=(FULL, 2.0), alt=ALT)
def rodsol(c):
    c.view(-3.4, 3.4, -1.35, 1.35)
    c.path([(XL - 0.2, -RR), (XR + 0.2, -RR), (XR + 0.2, RR), (XL - 0.2, RR)], color="ink", width=style.CTRL,
           closed=True, fill=tint("muted", 0.8), layer=0)
    xs = [XL + i * (XR - XL) / 12 for i in range(13)]
    for x in xs:
        outof(c, (x, RW), r=0.1)
        into(c, (x, -RW), r=0.1)
    for x in xs[1:-1:2]:
        outof(c, (x, RR - 0.08), r=0.07, color="accent")
        into(c, (x, -RR + 0.08), r=0.07, color="accent")
    c.arrow((-2.6, 0.18), (-2.2, 0.18), color="ink", width=style.VECTOR)
    c.label((-2.2, 0.18), r"\mathbf{H}", pos="right")
    c.arrow((-1.5, 0.18), (0.4, 0.18), color="ink", width=style.VECTOR)
    c.label((0.4, 0.18), r"\mathbf{M}", pos="right")
    c.arrow((-1.5, -0.2), (0.8, -0.2), color="accent", width=style.CURVE)
    c.label((0.8, -0.2), r"\mathbf{B}", pos="right", color="accent")
    c.text((2.0, 0.0), "not to scale", pos="center", color="mutedtext")
    c.label((XR + 0.1, RW), "I", pos="right")
    c.text((XR + 0.25, -0.35), "iron", pos="right", color="mutedtext")
