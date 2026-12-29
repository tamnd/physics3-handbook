"""F7, Chapter 1, fig:exr-rdp-stone, exercise exr:rdp-thrown-stone. Ptolemy's premise put to a number: a stone thrown
straight up from ground that moves east with the speed v of the turning Earth. If the stone kept no eastward motion of
its own, it would come down a distance d to the west of the hand that threw it, along the dashed path as seen from
the ground (after Ptolemy 1813, p. 20). A sketch, not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

D = 2.6                    # the drawn distance to the west
TOP = 1.2                  # the drawn height of the throw
HAND = (3.2, 0.0)

ALT = ("A level ground line with east at the right and west at the left. A hand point on the ground at the right "
       "has an accent arrow pointing right along the ground, labelled v. A short upward arrow from the hand "
       "point is labelled v zero. A solid vertical line goes up from the hand point. A dashed curve starts at "
       "the hand point, rises and comes down to a hollow ball on the ground to the left. A dimension line "
       "between the hollow ball and the hand point is labelled d.")


@figure("f7-01-exr-stone", size=(4.0, 2.0), alt=ALT)
def stone(c):
    ph.ground(c, -0.3, HAND[0] + 0.9, y=0.0)
    c.text((-0.3, 0.05), "west", pos="above right", gap=1)
    c.text((HAND[0] + 0.9, 0.05), "east", pos="above left", gap=1)
    # the path seen from the ground if the stone does not share the motion: a parabola to the west
    pts = []
    n = 60
    for k in range(n + 1):
        s = k / n
        pts.append((HAND[0] - D * s, 4 * TOP * s * (1 - s)))
    c.curve(pts, color="muted", width=0.9, dash="dashed")
    c.point((HAND[0] - D, 0.06), color="ink", hollow=True, r=2.6)
    # what is seen: straight up and down
    c.segment(HAND, (HAND[0], TOP), color="ink", width=0.7)
    c.arrow(HAND, (HAND[0] + 0.0, 0.55), color="ink", width=1.0, label="v_0", pos="right")
    c.arrow((HAND[0], -0.12), (HAND[0] + 0.7, -0.12), color="accent", width=1.2, label="v", pos="below")
    c.point(HAND, color="ink", r=2.2)
    ph.dimension(c, (HAND[0] - D, -0.42), (HAND[0], -0.42), "d")
    c.view(-0.4, HAND[0] + 1.0, -0.7, TOP + 0.25)
