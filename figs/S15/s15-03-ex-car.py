"""S15, Chapter 3, fig:kpe-ex-car (ex:kpe-car). The car of 1200 kg (CAR_M of _s15_03a.py) on a level road at 50 km/h
(CAR_KMH): the car from the helper, 1.6 units long, its mass written above it, and an open arrow of its velocity in
front of it, marked with the speed.
"""

from _s15_03a import CAR_KMH, CAR_M, car, open_arrow

from phb.figlib import figure
from phb.figlib import physics as ph

L = 1.6                                        # the car drawn

ALT = ("A small car seen from the side drives to the right on a level road. Its mass, 1200 kg, is written above it. "
       "An open arrow points to the right in front of the car, marked 50 km/h.")


@figure("s15-03-ex-car", size=(3.0, 1.1), alt=ALT)
def ex_car(c):
    ph.ground(c, -L - 0.3, 1.6, 0.0)
    car(c, 0.0, 0.0, s=L)
    c.label((-0.5 * L, 0.5 * L), rf"{CAR_M:.0f}\,\mathrm{{kg}}", pos="above", gap=3)
    y = 0.22 * L
    open_arrow(c, (0.15, y), (1.25, y), w=0.05, head=0.2)
    c.label((0.7, y + 0.05), rf"{CAR_KMH:.0f}\,\mathrm{{km/h}}", pos="above", gap=3)
