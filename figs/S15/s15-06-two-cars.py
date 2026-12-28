"""S15, Chapter 6, fig:imp-two-cars (mis:imp-heavier). A car of 1000 kg and a van of 2500 kg at one instant of a
head-on crash, seen from the side, right positive. The push of the van on the car and the push of the car on the
van start at the contact and have the same length, the same size of force, in opposite directions (the third
law). Both act for the same time, so their impulses have the same size (TC_J of _s15_06d.py).
"""

from _s15_06d import TC_M1, TC_M2, positive

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert TC_M1 == 1000 and TC_M2 == 2500
YF = 0.46           # the height of the contact
LF = 0.75           # the length of each force arrow

ALT = ("A small car at the left and a larger van at the right touch front to front on a level road. From the "
       "point where they touch, an arrow points left into the car, and an arrow of the same length points right "
       "into the van. Above the car: push of the van on the car. Above the van: push of the car on the van. "
       "Below the car: car, 1000 kg. Below the van: van, 2500 kg. "
       "A thin arrow at the lower left points right, marked positive.")


@figure("s15-06-two-cars", size=(4.3, 1.9), alt=ALT)
def two_cars(c):
    c.view(-1.95, 2.35, -0.55, 1.5)
    c.path([(-1.8, 0.0), (2.25, 0.0)], color="ink", width=style.VECTOR)
    ph.cart(c, (-0.8, 0.0), w=1.5, h=0.62, r=0.13, color="muted")
    ph.cart(c, (1.15, 0.0), w=2.2, h=0.9, r=0.17, color="muted")
    ph.force(c, (-0.05, YF), (-LF, 0.0), color="ink")
    ph.force(c, (0.05, YF), (LF, 0.0), color="ink")
    c.text((-0.95, 0.85), "push of the van on the car", pos="above")
    c.text((1.15, 1.19), "push of the car on the van", pos="above")
    c.text((-0.8, -0.03), "car, 1000 kg", pos="below")
    c.text((1.15, -0.03), "van, 2500 kg", pos="below")
    positive(c, (-1.85, -0.45), 0.45)
