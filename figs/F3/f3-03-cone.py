"""F3, Chapter 3, fig:itg-cone. A solid cone cut into discs, and its centre of mass at 3h/4 from the apex.

The cone has its apex at the origin, its axis along x, the height h = 3 and the radius R = 1.2 of its base (units of
the drawing). The disc at x = 1.8 has the radius r = R x/h = 0.72 (asserted), and the centre of mass sits at
x = 3h/4 = 2.25, the result of eq:itg-cone-cm.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

H, R, XD, DX = 3.0, 1.2, 1.8, 0.09
RD = R * XD / H
assert abs(RD - 0.72) < 1e-12

ALT = ("A solid cone lying on its side, seen from the side: its apex at the left on a horizontal x axis, and its "
       "round base of radius R on the right, at the height h from the apex. A thin disc across the cone at the "
       "position x is shaded, with its radius r marked from the axis to its rim and its thickness d x marked by a "
       "brace above it. A centre of mass sign sits on the axis three quarters of the way from the apex to the base.")


@figure("f3-03-cone", size=(WIDE, 2.4), alt=ALT)
def cone(c):
    c.path([(-0.3, 0), (H + 0.6, 0)], color="muted", width=style.CTRL, arrow="->")
    c.label((H + 0.6, 0), "x", pos="right")
    c.segment((0, 0), (H, R), width=style.CURVE)
    c.segment((0, 0), (H, -R), width=style.CURVE)
    ph.ellipse(c, (H, 0), 0.3, R, color="ink", width=style.CURVE)
    r2 = R * (XD + DX) / H
    c.region([(XD, -RD), (XD + DX, -r2), (XD + DX, r2), (XD, RD)], k=style.REGION_STRONG, edge="accent")
    ph.ellipse(c, (XD, 0), 0.18, RD, color="accent", width=style.CTRL)
    c.segment((XD - 0.2, 0), (XD - 0.2, RD), color="ink", width=style.CTRL, arrow="<->")
    c.label((XD - 0.2, RD / 2), "r", pos="left")
    c.brace((XD - 0.02, r2 + 0.12), (XD + DX + 0.02, r2 + 0.12), "\\mathrm{d}x")
    ph.cm_mark(c, (0.75 * H, 0), r=0.08)
    ph.dimension(c, (0, -R - 0.15), (H, -R - 0.15), label="h", offset=0.0)
    ph.dimension(c, (H + 0.45, 0), (H + 0.45, R), label="R", offset=0.0)
    c.point((0, 0), r=1.6)
