"""S14, Chapter 12, fig:spr-car (02-spr-two-springs). A car seen from the side with a spring between the body and each
wheel (two seen). (a) Empty. (b) With four people: the body sits lower, and the springs are shorter. The sink of 2.5 cm
(CAR_SINK of _s14_12a.py) is drawn about four times larger than to scale. A dashed line marks the bottom of the body of
the empty car in both panels.
"""

import numpy as np

from _s14_12a import CAR_SINK

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert abs(CAR_SINK - 0.0245) < 1e-3

ALT = ("Two panels, each with a car seen from the side on a road: a body with windows, two wheels, and a spring "
       "standing on the axle of each wheel and holding up the body. A dashed line marks the bottom of the body of the "
       "empty car. (a) The car is empty, and the body sits on the dashed line. (b) Four heads show in the windows; "
       "the body sits lower than the dashed line, and the springs are shorter.")

R = 0.17                 # the radius of a wheel
AXLE = R
SPRING = 0.36            # the spring of the empty car, in the drawing
DROP = 0.1               # the sink in the drawing


def car(c, y0, people):
    """The body of a car with the lower edge at y0, two springs from the axles up to it, the wheels and the road."""
    x0, x1 = -1.0, 1.0
    body = [(x0, y0), (x1, y0), (x1, y0 + 0.28), (0.6, y0 + 0.32), (0.32, y0 + 0.6), (-0.5, y0 + 0.6),
            (-0.75, y0 + 0.32), (x0, y0 + 0.3)]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    for wx0, wx1 in ((-0.62, -0.1), (0.0, 0.42)):
        c.path([(wx0 + 0.04, y0 + 0.34), (wx1, y0 + 0.34), (wx1, y0 + 0.54), (wx0 + 0.1, y0 + 0.54)], color="ink",
               width=style.CTRL, closed=True, fill="white")
    if people:
        for hx in (-0.45, -0.25, 0.12, 0.3):
            c.circle((hx, y0 + 0.44), 0.055, color="ink", width=style.CTRL, fill="muted!50")
    for wx in (-0.62, 0.62):
        c.circle((wx, AXLE), R, color="ink", width=style.VECTOR, fill="ink!65")
        c.circle((wx, AXLE), 0.06, color="ink", width=style.CTRL, fill="white")
        ph.spring(c, (wx, AXLE), (wx, y0), coils=5, width=0.12, lead=0.03)
    c.path([(-1.3, 0.0), (1.3, 0.0)], color="ink", width=style.VECTOR)


@figure("s14-12-car", size=(4.7, 1.55), panels=2, share=True, alt=ALT)
def car_fig(a, b):
    y_empty = AXLE + SPRING
    for p, y0, people, cap in ((a, y_empty, False, "empty"), (b, y_empty - DROP, True, "four people in it")):
        p.caption = cap
        car(p, y0, people)
        p.path([(-1.25, y_empty), (1.25, y_empty)], color="muted", dash="dashed")
        p.view(-1.3, 1.3, -0.05, 1.15)
