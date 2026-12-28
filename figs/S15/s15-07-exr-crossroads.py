"""S15, Chapter 7, fig:mom-exr-crossroads (exr:mom-crossroads), x to the east and y to the north. Two roads cross,
seen from above. Car A (1200 kg) comes from the west and car B (1600 kg) from the south, each with an open arrow
of velocity whose size the problem asks for. From the place where they meet, the dashed path of the wreck leaves
at 35 degrees north of east, with an open arrow marked 9.0 m/s; the angle is marked against a dotted line to the
east.
"""

from _s15_03a import open_arrow
from _s15_07c import CR_MA, CR_MB, CR_TH, CR_V, cosd, road, sind, top_car

from phb.figlib import figure, style
from phb.figlib import physics as ph

W = 0.5                        # the width of a road
LANE = 0.12                    # the distance of a lane from the centre line
assert (CR_MA, CR_MB, CR_V, CR_TH) == (1200.0, 1600.0, 9.0, 35.0)
E = (cosd(CR_TH), sind(CR_TH))
O = (LANE, -LANE)              # where the cars meet

ALT = ("Two roads cross, seen from above, with a dashed line along the middle of each. Car A, marked 1200 kg, comes "
       "from the left along the road from west to east, with an open arrow to the right marked v A. Car B, marked "
       "1600 kg, comes from the bottom along the road from south to north, with an open arrow up marked v B. From "
       "the middle of the crossing, a dashed line goes up and to the right; past the corner of the roads it ends in "
       "an open arrow marked 9.0 m/s. The angle between this line and a dotted line to the right is marked 35 "
       "degrees. Small axes in the lower left corner show x to the right and y up.")


def P(t):
    return (O[0] + t * E[0], O[1] + t * E[1])


@figure("s15-07-exr-crossroads", size=(4.2, 2.6), alt=ALT)
def fig(a):
    road(a, -2.1, 2.1, -1.35, 1.35, W)
    top_car(a, (-1.25, -LANE), "east", name="A")
    open_arrow(a, (-0.98, -LANE), (-0.55, -LANE))
    a.label((-1.25, -W / 2), r"1200\,\mathrm{kg}", pos="below", gap=3)
    a.label((-0.765, -W / 2), "v_A", pos="below", gap=3)
    top_car(a, (LANE, -1.05), "north", name="B")
    open_arrow(a, (LANE, -0.78), (LANE, -0.42))
    a.label((W / 2, -1.05), r"1600\,\mathrm{kg}", pos="right", gap=3)
    a.label((W / 2, -0.6), "v_B", pos="right", gap=3)
    a.path([O, P(1.3)], color="ink", width=style.CTRL, dash="dashed")
    open_arrow(a, P(1.3), P(1.75))
    a.label(P(1.52), r"9.0\,\mathrm{m/s}", pos="above left", gap=4)
    v = P(0.95)
    a.path([v, (v[0] + 0.55, v[1])], color="muted", width=style.CONSTR, dash="dotted")
    a.angle(v, (v[0] + 1.0, v[1]), P(1.3), label=r"35^\circ", r=18)
    ph.coord_axes(a, (-1.95, -1.25), 0.32)
