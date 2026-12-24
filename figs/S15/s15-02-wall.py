"""S15, Chapter 2, fig:wrk-wall (sec:wrk-force-and-distance). A person pushes on a wall that does not move: a stick
person 1.75 m tall (the head on the neck), leaning in, the front arm level, the hand flat on the wall. The solid
arrow is the push of the hands on the wall, from the point where the hand presses, into the wall (not to scale). No
displacement arrow is drawn, because the wall stays where it is.
"""

from _s15_02b import hand, person

from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 1.75                       # the person (m)
WX, WW, WH = 0.86, 0.75, 2.2   # the wall: its face, its thickness and its height (m)

ALT = ("A stick figure stands at the left and leans in toward a wall at the right, one arm stretched out level with "
       "the hand flat on the wall. A solid arrow starts where the hand presses and points to the right, into the "
       "wall, marked push. No other arrow is drawn.")


@figure("s15-02-wall", size=(3.0, 2.2), alt=ALT)
def wall(c):
    ph.ground(c, -0.5, WX, 0.0)
    c.path([(WX, 0.0), (WX + WW, 0.0), (WX + WW, WH), (WX, WH)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!35")
    tip = person(c, (0.0, 0.0), H, arm=0.0, back=-20.0, lean=0.2, stride=0.15)
    p = (WX, tip[1])
    c.path([tuple(tip), p], color="ink", width=style.CURVE)
    hand(c, p, s=0.3, turn="right")
    c.text(tuple(ph.force(c, p, (0.5, 0.0), kind="push")), "push", pos="above", gap=3)
