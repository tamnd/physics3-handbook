"""S15, Chapter 2, fig:wrk-stairs (ex:wrk-stairs). The bag of the porter (15 kg, PORTER_M of _s15_02a.py) carried up
a flight of stairs that rises 6.0 m over a run of 9.0 m (PORTER_RISE, PORTER_RUN), drawn in metres with 12 steps and
a short landing at the top. The bag (drawn 0.8 m by 0.56 m, larger than it is) is solid where it starts, above the
second step, and dashed where it ends, 9.0 m along and 6.0 m up. The solid arrow from the grip is the upward push of
the hand (147.15 N, not to scale); the open arrow, from grip to grip, is the displacement of 10.817 m (PORTER_D),
at theta = 56.31 degrees (PORTER_ANGLE) to the push, marked by its arc. The dashed line at the right, from the height
of the first grip to the last, is the component of the displacement along the push: the rise of 6.0 m.
"""

from _s15_02a import PORTER_RISE, PORTER_RUN
from _s15_02b import angle_mark, bag, open_arrow, stairs

from phb.figlib import figure, style
from phb.figlib import physics as ph

N, LAND = 12, 0.6               # the steps and the length of the landing at the top (m)
BW, BH = 0.8, 0.56              # the bag as drawn (m)
X0, Y0 = 0.9, 1.75              # the middle of the bag where it starts (m)

ALT = ("A flight of stairs rises to the right from a floor to a short landing. Above the second step a bag hangs "
       "in the air, and a solid arrow points straight up from its handle, marked push. An open arrow runs from the "
       "handle up to the right, parallel to the stairs, to the handle of a dashed outline of the bag beyond the top "
       "of the stairs. A small arc between the open arrow and the solid arrow is marked theta. A vertical dashed "
       "line at the right, from the height of the first handle up to the second, is marked 6.0 m.")


@figure("s15-02-stairs", size=(4.6, 3.0), alt=ALT)
def stairs_fig(c):
    stairs(c, 0.0, 0.0, PORTER_RUN, PORTER_RISE, N)
    c.path([(PORTER_RUN, 0.0), (PORTER_RUN + LAND, 0.0), (PORTER_RUN + LAND, PORTER_RISE), (PORTER_RUN, PORTER_RISE)],
           color=None, closed=True, fill="muted!20", layer=1)
    c.path([(PORTER_RUN, PORTER_RISE), (PORTER_RUN + LAND, PORTER_RISE), (PORTER_RUN + LAND, 0.0)], color="ink",
           width=style.VECTOR)
    ph.ground(c, -0.8, PORTER_RUN + LAND + 1.4, 0.0, depth=0.3, gap=0.35)
    s, _ = bag(c, (X0, Y0), BW, BH)
    e, _ = bag(c, (X0 + PORTER_RUN, Y0 + PORTER_RISE), BW, BH, dashed=True)
    open_arrow(c, tuple(s), tuple(e), w=0.08, head=0.36)
    c.text(tuple(ph.force(c, s, (0.0, 2.2), kind="push")), "push", pos="above", gap=2)
    angle_mark(c, s, e, s + (0.0, 1.0), r"\theta", r=16, at=1.2)
    c.path([(e[0], s[1]), tuple(e)], color="ink", width=style.VECTOR, dash="dashed")
    c.label((e[0], (s[1] + e[1]) / 2), rf"{PORTER_RISE:.1f}\,\mathrm{{m}}", pos="right", gap=3)
