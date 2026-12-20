"""E1, Chapter 12, fig:mxw-exr-wire-end. A wire along the negative z axis (drawn up the page) ends on a small ball at
the origin. A circle of radius s at the height z = 1.1 above the ball goes round the axis, seen at a slant, and the
flat disc inside it is shaded."""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A vertical wire comes up from the bottom with the current I and ends on a small ball. Above the ball, at the "
       "height z, a shaded flat disc of radius s, seen at a slant, has its centre on the axis. A dashed line "
       "continues the axis up through the disc.")


@figure("e1-12-exr-wire-end", size=(WIDE * 0.6, 2.6), alt=ALT)
def exr_wire_end(c):
    c.view(-1.4, 1.6, -1.9, 1.7)
    ph.wire(c, [(0, -1.85), (0, -0.12)])
    c.circle((0, 0), 0.12, color="accent", width=style.VECTOR, fill=tint("accent", 0.7))
    c.label((0.1, 0.05), "Q", pos="right", color="accent")
    c.path([(0, 0.12), (0, 1.6)], color="muted", width=style.CTRL, dash="dashed")
    ph.ellipse(c, (0, 1.1), 0.9, 0.22, color="accent", width=style.CURVE, fill=tint("accent", 0.8))
    c.point((0, 1.1), r=1.2)
    ph.dimension(c, (0, 1.1), (0.9, 1.1), "s", offset=0.0)
    ph.dimension(c, (-1.15, 0), (-1.15, 1.1), "z", offset=0.0)
    c.helper((-1.25, 0), (-0.15, 0))
    c.helper((-1.25, 1.1), (-0.9, 1.1))
    ph.current(c, (0, -1.8), (0, -0.6), label="I", side=-1, length=0.5)
