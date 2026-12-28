"""S15, Chapter 8, fig:cmo-lean. A person, the stick model of _s15_08b.py with the arms down, leans forward as one
rigid body about the ankles. The base of support runs from the heel to the toe. The weight acts at the centre of
gravity, and a dashed plumb line goes on from it to the floor. (a) Standing: the line meets the floor near the middle
of the base. (b) Leaning a little: the line still meets the base, near the toe. (c) Leaning further: the line meets
the floor in front of the toe, outside the base, and the person falls. All panels share one scale.
"""

from _s15_08b import HEEL, LEAN_DEG, POSE_STAND, TOE, draw_body, floor, place, weight

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

VIEW = (-0.55, 0.95, -0.3, 1.85)

ALT = ("Three panels drawn to the same scale, each with a stick person seen from the side, facing right, standing "
       "on a floor with a short foot. A centre of mass sign sits at the hips, a solid arrow in the accent colour "
       "points straight down from it, and a dashed line goes on from the arrow to the floor. (a) The person stands "
       "upright; the arrow is marked F g, and a brace under the foot, from the heel to the toe, is marked base. The "
       "dashed line meets the floor inside the base. (b) The person leans forward a little; the dashed line meets "
       "the floor near the toe, still inside the base. (c) The person leans further; the dashed line meets the floor "
       "in front of the toe, outside the base.")


def panel(c, deg, first=False):
    c.view(*VIEW)
    floor(c, VIEW[0] + 0.05, VIEW[1] - 0.05)
    c.path([(-HEEL, 0.0), (TOE, 0.0)], color="ink", width=2.0)
    j = place(POSE_STAND, (0.0, 0.0), -deg, about="foot")
    draw_body(c, j)
    cm = j["cm"]
    tip = weight(c, cm, 0.4, "F_g" if first else None)
    c.path([tip, (tip[0], 0.0)], color="muted", width=style.CTRL, dash="dashed")
    ph.cm_mark(c, cm, r=0.05)
    if first:
        c.brace((TOE, -0.1), (-HEEL, -0.1), "base", math=False)


@figure("s15-08-lean", size=(5.0, 2.2), panels=3, alt=ALT)
def fig(a, b, c):
    a.caption = "standing"
    b.caption = "leaning"
    c.caption = "falling"
    panel(a, LEAN_DEG[0], first=True)
    panel(b, LEAN_DEG[1])
    panel(c, LEAN_DEG[2])
