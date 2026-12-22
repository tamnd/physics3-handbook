"""S14, Chapter 3, fig:acc-exr-hazard. A ball rolls into the road 25 m ahead of a car, for exr:acc-hazard (made up).

The car drives to the right; the ball is 25 m ahead of its front when the driver sees it. Not to scale.
"""

from phb.figlib import figure, school
from phb.figlib import physics as ph

ALT = ("A road seen from the side, with a car on the left that faces right. Ahead of the car a ball lies on the road. "
       "A dimension line from the front of the car to the ball is marked 25 m.")


@figure("s14-03-exr-hazard", size=(4.4, 1.1), alt=ALT)
def hazard(c):
    school.road(c, -0.3, 6.6, y=0.0, width=0.3)
    school.car(c, (0.6, 0.0), s=1.0, color="accent")
    ph.ball(c, (5.4, 0.13), r=0.12, fill="muted", k=0.5)
    ph.dimension(c, (1.1, 0.75), (5.4, 0.75), r"25\,\mathrm{m}")
