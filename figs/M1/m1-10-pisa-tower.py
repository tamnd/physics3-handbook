"""M1, Chapter 10, fig:pisa-tower. The Tower of Pisa in the plane of its tilt, after Burland, Jamiolkowski and Viggiani
2009 (refs/burland2009.yaml; data set data/M1/pisa-tower): a ring foundation 19.60 m wide, the centre of gravity
22.6 m above the foundation, the tilt 5.5 degrees in 1993, and a height of nearly 60 m. (a) The tower at 5.5 degrees:
the centre of gravity is 22.6 sin(5.5) = 2.17 m to the south of the centre of the base. (b) The tilt at which a rigid
tower on rigid ground would tip, arctan(9.80/22.6) = 23.4 degrees. The tower is drawn as a straight cylinder of
15.5 m on its foundation, with its bell tower on top; the real tower is a little curved."""

import math

from _m1_10 import BODY, GROUND, add, cg_mark, dim, ground, rot

from phb.figlib import FULL, figure, style, tint

D_F, H_CG, TILT = 19.60, 22.6, 5.5
OFFSET = H_CG * math.sin(math.radians(TILT))
TIP = math.degrees(math.atan(D_F / 2 / H_CG))
assert abs(OFFSET - 2.166) < 1e-3 and round(OFFSET, 1) == 2.2 and abs(TIP - 23.44) < 0.01
S = 0.04     # units of the drawing for each metre

ALT = ("Two drawings of the Tower of Pisa as a tall cylinder with a smaller bell tower on top, standing on a wider "
       "foundation, and leaning to the right, which is south. (a) The tower at 5.5 degrees. "
       "Its centre of gravity is marked 22.6 metres above the foundation, and a dashed vertical line from it meets "
       "the base 2.2 metres to the south of the centre of the base, well inside the base, which is 19.6 metres wide. "
       "(b) The tower at 23 degrees. The dashed vertical line from the centre of gravity now passes through the south "
       "edge of the base.")


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def tower(c, centre, deg, col="ink"):
    """The tower turned by deg to the south (to the right) about the point `centre` of the bottom of its foundation;
    gives the centre of gravity."""
    def at(p):
        return add(centre, rot((p[0] * S, p[1] * S), -deg))
    found = rect(-D_F / 2, 0, D_F / 2, 3.0)
    shaft = rect(-7.75, 3.0, 7.75, 52.0)
    bell = rect(-3.5, 52.0, 3.5, 58.0)
    c.polygon([at(p) for p in found], fill=tint("ink", 0.7), color=col, width=style.VECTOR)
    c.polygon([at(p) for p in shaft], fill=BODY, color=col, width=style.VECTOR)
    c.polygon([at(p) for p in bell], fill=BODY, color=col, width=style.VECTOR)
    for y in (11.0, 18.0, 25.0, 32.0, 39.0, 46.0):   # the galleries
        c.segment(at((-7.75, y)), at((7.75, y)), color="muted", width=style.CONSTR)
    g = at((0, H_CG))
    cg_mark(c, g, r=0.06)
    return g


@figure("m1-10-pisa-tower", size=(FULL, 2.8), alt=ALT)
def pisa(c):
    # (a) 1993
    o = (0.6, 0.0)
    ground(c, -0.4, 1.7, 0.0, step=0.2, depth=0.12, color=GROUND)
    g = tower(c, o, TILT)
    c.segment((g[0], g[1] + 0.25), (g[0], 0.0), color="accent", width=style.CTRL, dash="dashed")
    dim(c, (o[0] - D_F / 2 * S, 0.0), (o[0] + D_F / 2 * S, 0.0), "19.6\\,\\mathrm{m}", off=(0, -0.3))
    dim(c, o, g, "22.6\\,\\mathrm{m}", off=rot((-0.5, 0.0), -TILT), pos="left")   # along the axis, outside the shaft
    c.segment(o, add(o, rot((0, 2.45), -TILT)), color="muted", width=style.CONSTR, dash="dotted")   # the axis
    c.angle(g, o, (g[0], 0.0), r=12)
    c.label(add(g, (0.0, -0.2)), "5.5^\\circ", pos="left")    # the wedge is too narrow for the label
    c.text((o[0], -0.85), "(a) 1993", pos="center")
    # (b) the rigid limit
    e = (4.0, 0.0)
    ground(c, 2.6, 5.4, 0.0, step=0.2, depth=0.12, color=GROUND)
    o = add(e, rot((-D_F / 2 * S, 0), -TIP))
    g = tower(c, o, TIP, col="ink")
    assert abs(g[0] - e[0]) < 1e-9
    c.segment((g[0], g[1] + 0.25), (g[0], -0.05), color="accent", width=style.CTRL, dash="dashed")
    c.angle(e, add(e, rot((-1, 0), -TIP)), add(e, (-1, 0)), label="23^\\circ", r=26)
    c.text((e[0] - 0.4, -0.85), "(b) rigid limit", pos="center")
    c.arrow((4.75, -0.55), (5.3, -0.55), color="mutedtext", width=style.CTRL)
    c.text((4.7, -0.55), "south", pos="left", color="mutedtext")
