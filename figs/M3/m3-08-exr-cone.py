"""M3, Chapter 8, fig:gyr-exr-cone (exr:gyr-cone). A solid cone spun on its point, seen from the side: the tip O,
the height h, the radius R of the base and the centre of mass C at l = 3h/4 from the tip, drawn with h = 4.0 and
R = 2.0 (cm), upright."""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

H, RB = 4.0, 2.0
ALT = ("A cone standing on its point O, with its round base on top. The height h runs from O to the centre of the "
       "base, and the radius R of the base is marked across the top. A dot C on the axis, three quarters of the way "
       "up, is at the distance l from O.")


@figure("m3-08-exr-cone", size=(HALF, 2.0), alt=ALT)
def cone(c):
    c.polygon([(0, 0), (RB, H), (-RB, H)], fill="ink!12", color="ink", width=style.CURVE)
    c.path([(0, 0), (0, H)], color="muted", width=style.CONSTR, dash="dashed")
    c.point((0, 0.75 * H), r=1.8)
    c.label((0, 0.75 * H), "C", pos="left", gap=3)
    c.point((0, 0), r=1.6)
    c.label((0, 0), "O", pos="below", gap=3)
    ph.dimension(c, (RB + 0.6, 0), (RB + 0.6, H), "h")
    ph.dimension(c, (0, H + 0.45), (RB, H + 0.45), "R")
    ph.dimension(c, (-RB - 0.5, 0), (-RB - 0.5, 0.75 * H), "l")
    c.path([(-RB - 0.6, 0), (-0.1, 0)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(-RB - 0.6, 0.75 * H), (-0.1, 0.75 * H)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(RB + 0.1, 0), (RB + 0.7, 0)], color="muted", width=style.CONSTR, dash="dotted")
