"""S14, Chapter 3, fig:acc-predict. The "Predict" box of the chapter: two cars brake on one straight road.

The axis x points east (to the right). Car A drives east and brakes; car B drives west and brakes. Their velocities
(open arrows) have opposite signs. The answer is in sec:acc-changing-velocity: car A has a < 0, but car B, which also
slows down, has a > 0. The figure shows no acceleration arrows, so that it does not give the answer away.
"""

from _s14_03a import open_arrow

from phb.figlib import figure, school, style

ALT = ("A straight road seen from the side. Car A on the left faces right, with an open arrow to the right above it "
       "marked v and the word braking. Car B on the right faces left, with an open arrow to the left above it marked "
       "v and the word braking. Under the road an axis x points right, with west at the left end and east at the "
       "right end.")


@figure("s14-03-predict", size=(4.6, 1.75), alt=ALT)
def predict(c):
    school.road(c, 0.0, 8.0, y=0.0, width=0.35)
    school.car(c, (2.0, 0.0), s=1.5, color="accent")
    school.car(c, (6.0, 0.0), s=1.5, color="muted", left=True)
    open_arrow(c, (1.3, 1.25), (3.0, 1.25))
    open_arrow(c, (6.7, 1.25), (5.0, 1.25))
    c.label((3.0, 1.25), "v", pos="right", color="accent", gap=3)
    c.label((5.0, 1.25), "v", pos="left", color="accent", gap=3)
    c.text((2.15, 1.55), "car A, braking", pos="above")
    c.text((5.85, 1.55), "car B, braking", pos="above")
    y = -0.55
    c.path([(0.2, y), (8.0, y)], color="ink", width=style.AXIS, arrow="->")
    c.label((8.0, y), "x", pos="right", gap=2)
    c.text((0.2, y), "west", pos="left")
    c.text((7.4, y), "east", pos="below")
