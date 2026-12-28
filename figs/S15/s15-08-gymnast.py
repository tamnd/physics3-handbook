"""S15, Chapter 8, fig:cmo-gymnast, with no air drag. A gymnast does a front somersault in a tuck: she leaves the
floor at 4.0 m/s along and 4.2 m/s up (round model values for the drawing) and lands upright. The body is the stick
model of _s15_08b.py, drawn to scale at four equal times of the flight, turned by a third of a turn each time. The
centre of mass of each drawn body sits on one parabola, in the accent, whatever the arms and legs do.
"""

import numpy as np

from _s15_08b import GY_T, GY_VX, GY_VY, POSE_TUCK, POSE_UP, UP_CM, G, draw_body, floor, place

from phb.figlib import figure
from phb.figlib import physics as ph

FRAMES = [(0.0, POSE_UP, 0.0), (1 / 3, POSE_TUCK, -120.0), (2 / 3, POSE_TUCK, -240.0), (1.0, POSE_UP, -360.0)]
# (share of the flight time, pose, turn in degrees)
Y0 = -UP_CM                                 # the floor, below the centre of mass at take-off

ALT = ("A side view of a floor with four stick figures of one gymnast, from left to right. The first stands upright "
       "with the arms above the head, at take-off. The next two are curled up in a tuck, the first turned a third of "
       "a turn forward and the second two thirds of a turn. The last stands upright with the arms up, on landing. A "
       "parabola in the accent colour passes through a centre of mass sign on each figure.")


@figure("s15-08-gymnast", size=(4.4, 2.1), alt=ALT)
def fig(c):
    floor(c, -0.7, GY_VX * GY_T + 0.7, Y0)
    t = np.linspace(0.0, GY_T, 121)
    c.curve(np.stack([GY_VX * t, GY_VY * t - 0.5 * G * t * t], axis=1))
    for share, pose, turn in FRAMES:
        s = share * GY_T
        p = (GY_VX * s, GY_VY * s - 0.5 * G * s * s)
        draw_body(c, place(pose, p, turn))
        ph.cm_mark(c, p, r=0.06)
