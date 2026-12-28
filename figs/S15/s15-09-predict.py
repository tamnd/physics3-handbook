"""S15, Chapter 9, fig:trq-predict (the Predict of the opening). The same light ladder (3.2 units long) leans on a
wall, (a) steep at 75 degrees and (b) shallow at 55 degrees to the ground, with a painter standing halfway up each.
(The answer is in sec:trq-ladder: the shallow ladder needs more friction at its foot, so it slips first.)
"""

from _s15_09a import PRED_SHALLOW, PRED_STEEP, ladder_scene

from phb.figlib import figure

ALT = ("Two panels, each with a wall on the right, the ground, and the same ladder leaning on the wall with a stick "
       "painter halfway up who holds the ladder with both hands. (a) The ladder is steep, with an angle of 75 "
       "degrees marked between the ground and the ladder at its foot. (b) The ladder is shallow, with an angle of "
       "55 degrees marked at its foot.")


@figure("s15-09-predict", size=(4.0, 2.3), panels=2, ratios=(0.75, 1.0), alt=ALT)
def predict(a, b):
    a.caption = "steep"
    b.caption = "shallow"
    for c, ang in ((a, PRED_STEEP), (b, PRED_SHALLOW)):
        foot, top, feet = ladder_scene(c, ang)
        c.angle(tuple(foot), (foot[0] + 1.0, 0.0), tuple(top), label=rf"{ang:.0f}^\circ", r=14)
