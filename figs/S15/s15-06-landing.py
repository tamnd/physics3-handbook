"""S15, Chapter 6, fig:imp-landing (sec:imp-sport). A person lands on the ground after a jump down, seen from the
side, up positive. (a) Straight legs: the hips stop within about 1 cm (LAND_D of _s15_06d.py). (b) Bent knees: the
hips sink a distance d of about 0.30 m from the height of the first touch (dashed) while the person stops. The
arrow from the heel is the push of the ground on the person, not to scale: in (a) it is about 23 times the push in
(b), and its arrow is twice as long.
"""

from _s15_06d import LAND_D, LAND_GROUND, positive_up, standing

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert LAND_D == (0.01, 0.30) and 20 < LAND_GROUND[0] / LAND_GROUND[1] < 25
HIP = 0.9          # the height of the hip with straight legs (thigh and shin 0.45 each)
XA = -0.15         # the heel, where the push of the ground is drawn
LF = 0.9           # the length of the force arrow in (a); (b) is half as long

ALT = ("Two side views of a stick person who lands on hatched ground, facing right. A thin arrow at the right of "
       "each panel points up, marked positive. (a) The person stands with straight legs, marked d about 1 cm at "
       "the hip. A long arrow from the heel points up, marked push of the ground. (b) The person has bent knees "
       "and leans forward. A dashed line marks the height of the hip at the first touch, and a double arrow down "
       "to the hip is marked d about 0.3 m. A shorter arrow from the heel points up, marked push of the ground.")


@figure("s15-06-landing", size=(4.9, 2.2), panels=2, alt=ALT)
def landing(a, b):
    for c in (a, b):
        c.view(-1.35, 1.15, -0.2, 1.75)
        ph.ground(c, -0.45, 0.6, 0.0)
        positive_up(c, (0.6, 0.25), 0.45)

    a.caption = "straight legs"
    standing(a, (0.0, 0.0), (0.0, HIP))
    ph.force(a, (XA, 0.0), (0.0, LF), color="ink")
    a.text((XA - 0.05, 0.5), "push of the ground", pos="left")
    a.label((0.06, HIP), r"d \approx 1\,\mathrm{cm}", pos="right")

    b.caption = "bent knees"
    hip = (-0.12, HIP - LAND_D[1])          # the drawing is in metres
    standing(b, (0.0, 0.0), hip, tilt=28.0)
    ph.force(b, (XA, 0.0), (0.0, LF / 2), color="ink")
    b.text((XA - 0.05, 0.25), "push of the ground", pos="left")
    b.path([(-0.62, HIP), (0.0, HIP)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([(-0.62, hip[1]), (hip[0] - 0.06, hip[1])], color="muted", width=style.CONSTR)
    b.path([(-0.5, HIP), (-0.5, hip[1])], color="muted", width=style.CONSTR, arrow="<->")
    b.label((-0.52, (HIP + hip[1]) / 2), r"d \approx 0.3\,\mathrm{m}", pos="left")
