"""S14, Chapter 9, fig:wgt-opening (index.md). A person of 60 kg on a bathroom scale in a lift that rides up. (a) The
lift starts up with an acceleration of 1.2 m/s^2 up: the scale shows 67.3 kg. (b) It moves up at a steady speed, with
no acceleration: 60.0 kg. (c) It slows down at 1.2 m/s^2 to stop at a floor: the acceleration points down, 52.7 kg.
The readings are LIFT_READ of _s14_09a.py. The arrow beside each lift is the acceleration, not to a scale.
"""

from _s14_09a import LIFT_READ, bath_scale, leader, lift, reading

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Three panels, each a lift seen from the side, hanging from its cable. In each lift a stick person stands on "
       "a flat bathroom scale, and a display beside the person, linked to the scale by a thin line, shows the "
       "reading. (a) Starts up: an arrow beside the lift points up, marked a; the display shows 67.3 kg. (b) Moves "
       "up steadily: beside the lift the words a = 0; the display shows 60.0 kg. (c) Stops: an arrow beside the "
       "lift points down, marked a; the display shows 52.7 kg.")

TITLES = ("starts up", "moves up steadily", "stops")
W, H = 1.05, 1.35


@figure("s14-09-opening", size=(5.3, 2.2), panels=3, alt=ALT)
def opening(*panels):
    for i, c in enumerate(panels):
        c.caption = TITLES[i]
        lift(c, 0.0, 0.0, w=W, h=H, cable=0.25)
        top = bath_scale(c, (0.3, 0.0), w=0.36, h=0.07)
        ph.person(c, (0.3, top[1]), h=0.95, arm=-75.0)
        reading(c, (0.76, 0.42), LIFT_READ[i], w=0.44, h=0.17)
        leader(c, (0.62, 0.335), (0.38, 0.06))
        x = W + 0.16
        if i == 0:
            c.arrow((x, 0.45), (x, 0.95), color="ink", width=style.VECTOR, label="a", pos="right")
        elif i == 2:
            c.arrow((x, 0.95), (x, 0.45), color="ink", width=style.VECTOR, label="a", pos="right")
        else:
            c.label((x - 0.06, 0.7), "a = 0", pos="right")
