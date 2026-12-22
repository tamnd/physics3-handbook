"""S14, Chapter 8, fig:trd-truck-fly (sec:trd-third-law). The front of the truck of the Predict and the fly, at the
instant of the hit, drawn a little apart so that each arrow sits on its own body: the push of the truck on the fly
(forward, on the fly) and the push of the fly on the truck (backward, on the windscreen). The two arrows have the
same length and the same mark. The fly is drawn far too large; no values (the text gives them, from TRUCK_* and FLY_*
of _s14_08a.py).
"""

import numpy as np

from _s14_08a import fly, pair_marks, truck

from phb.figlib import figure
from phb.figlib import physics as ph

F = 0.5

ALT = ("The front part of a truck seen from the side, facing right, and a fly in front of its windscreen, drawn "
       "a little apart from it. From the fly an arrow points to the right, marked push of the truck on the fly. From "
       "the windscreen an arrow of the same length points to the left, into the cab; its label, push of the fly on "
       "the truck, is written above the front of the cab and the fly. Each arrow has one small stroke across it.")


@figure("s14-08-truck-fly", size=(5.3, 1.6), alt=ALT)
def truck_fly(c):
    ph.ground(c, -0.3, 2.9, 0.0)
    front = truck(c, -0.6, 0.0, L=2.0, H=0.75)
    pf = np.array([front[0] + 0.32, front[1]])
    fly(c, pf, s=0.3)
    on_fly = pf + (0.08, 0.0)
    on_truck = np.array([front[0], front[1]])
    ph.force(c, on_fly, (F, 0.0))
    ph.force(c, on_truck, (-F, 0.0))
    pair_marks(c, on_fly, (F, 0.0))
    pair_marks(c, on_truck, (-F, 0.0))
    c.text(tuple(on_fly + (F, 0.0)), "push of the truck on the fly", pos="right", gap=3)
    c.text((on_truck[0] - 0.05, 0.79), "push of the fly on the truck", pos="above", gap=2)
