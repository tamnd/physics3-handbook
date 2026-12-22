"""E3, Chapter 1, fig:lit-pinhole. The pinhole camera.

An object of height h at the distance d in front of a small hole, and the screen at the distance d' behind it. The ray
from the top of the object through the hole meets the screen below the axis, so the image is upside down, and the two
similar triangles give h' = h d'/d (eq:lit-pinhole). In the drawing h = 1.6, d = 4.0 and d' = 2.0, so h' = 0.8.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, D, DI = 1.6, 4.0, 2.0
HI = H * DI / D
assert HI == 0.8

ALT = ("An upright arrow on the left is the object, of height h, at the distance d from a wall with a small hole. A "
       "screen is at the distance d prime behind the hole. Two straight rays, from the top and the foot of the "
       "arrow, cross at the hole and land on the screen, where they make a smaller arrow that points down, of height "
       "h prime.")


@figure("e3-01-pinhole", size=(FULL * 0.85, 2.0), alt=ALT)
def pinhole(c):
    c.view(-4.6, 2.9, -1.5, 2.25)
    c.segment((0.0, 0.06), (0.0, 1.9), width=1.8)
    c.segment((0.0, -0.06), (0.0, -1.3), width=1.8)
    c.segment((DI, -1.3), (DI, 1.9), width=1.2)
    c.arrow((-D, 0.0), (-D, H), color="ink", width=1.2)
    c.arrow((DI, 0.0), (DI, -HI), color="accent", width=1.2)
    c.segment((-D, H), (DI, -HI), color="accent", width=style.CONSTR)
    c.segment((-D, 0.0), (DI, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    c.label((-D, H / 2), "h", pos="left")
    c.label((DI, -HI / 2), "h'", pos="right")
    ph.dimension(c, (-D, -1.0), (0.0, -1.0), "d")
    ph.dimension(c, (0.0, -1.0), (DI, -1.0), "d'")
    c.text((0.0, 1.9), "hole", pos="above")
    c.text((DI, 1.9), "screen", pos="above")
