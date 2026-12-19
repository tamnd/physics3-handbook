"""E1, Chapter 5, fig:cap-exr-image-ball (exr:cap-image-ball). A small ball of mass m with the charge q at the
height a below a large grounded metal plate, and its image -q at the height a above the plate (dashed)."""

from phb.figlib import HALF, figure, tint
from phb.figlib import physics as ph

ALT = ("A large horizontal metal plate. A small charged ball q is at the distance a below it. The dashed image "
       "charge minus q is drawn the same distance a above the plate. The weight mg of the ball points down.")


@figure("e1-05-exr-image-ball", size=(HALF, 2.0), alt=ALT)
def exr_image_ball(c):
    c.view(-1.8, 1.8, -1.8, 1.5)
    c.region([(-1.6, 0), (1.6, 0), (1.6, 0.4), (-1.6, 0.4)], color="muted", k=0.8)
    c.path([(-1.6, 0), (1.6, 0)], color="ink", width=1.4)
    ph.charge(c, (0, -1.0), 1.0, r=0.13)
    c.label((0.15, -1.0), "q,\\ m", pos="right")
    c.circle((0, 1.0), 0.13, color="muted", width=0.8, dash="dashed")
    c.label((0, 1.0), "-", pos="center", gap=0, color="mutedtext", size="footnotesize", tick=True)
    c.label((0.15, 1.0), "-q", pos="right", color="mutedtext")
    ph.dimension(c, (-0.6, -1.0), (-0.6, 0.0), "a")
    ph.dimension(c, (-0.6, 0.0), (-0.6, 1.0), "a")
    c.arrow((0, -1.15), (0, -1.75), color="accent", width=1.2, label="mg", pos="right")
    c.text((1.5, 0.2), "metal", pos="left", color="mutedtext")
