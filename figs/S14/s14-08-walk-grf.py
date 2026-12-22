"""S14, Chapter 8, fig:trd-walk-grf (sec:trd-walking, ex:trd-walker). REAL DATA (data/S14/walking-grf, Fukuchi,
Fukuchi and Duarte 2018): the push of a force plate on the left foot of a walker of 74.3 kg during one contact, against
the time from the landing. (a) The up part, with the weight m g = 728.9 N as a dashed line. (b) The forward part, with
the backward area (-22.12 N s) and the forward area (+22.01 N s) shaded. A dashed vertical line at 0.560 s, where the
right foot lands, and a dot at 0.500 s, the instant of ex:trd-walker (749.3 N up, 84.6 N forward).
"""

import numpy as np

from _s14_08b import EX_FWD, EX_T, EX_UP, WALK_FWD, WALK_OTHER, WALK_T, WALK_UP, WALK_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (EX_T, EX_FWD, EX_UP, round(WALK_W, 1), round(WALK_OTHER, 3)) == (0.5, 84.6, 749.3, 728.9, 0.56)

ALT = ("Two graphs against the time t in seconds, from 0 to 0.7, one above the other. The top graph: the up force F up "
       "in newtons, from 0 to 900. The curve rises fast to a first hump above 800, dips to a valley under 600, rises to "
       "a second hump a little above 750, and falls to zero near 0.67 s. A dashed horizontal line marked weight lies "
       "near 730. The bottom graph: the forward force F forward in newtons, from minus 150 to 150. The curve first goes down to "
       "about minus 130, crosses zero near 0.38 s, rises to about 150 and falls to zero. The area under the axis is "
       "shaded and marked backward; the area above it is shaded and marked forward. In both graphs a "
       "dashed vertical line near 0.56 s is marked right foot lands, and a dot sits on the curve at 0.5 s.")

X1 = 0.72


@figure("s14-08-walk-grf", size=(4.9, 3.5), aspect="auto", alt=ALT)
def walk_grf(c):
    up = ph.Frame(c, (0, X1), (0, 900), box=(0.0, 1.75, 3.6, 3.05))
    up.axes("t", r"F_\text{up}", "s", "N", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7],
            xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7"], yticks=[0, 200, 400, 600, 800],
            over=(0.08, 0.08))
    up.curve((WALK_T, WALK_UP))
    c.path([up(0, WALK_W), up(X1, WALK_W)], color="ink", width=style.CTRL, dash="dashed")
    c.text(tuple(up(0.715, WALK_W)), "weight", pos="above left", gap=2)

    fw = ph.Frame(c, (0, X1), (-150, 150), box=(0.0, 0.0, 3.6, 1.3))
    fw.axes("t", r"F_\text{forward}", "s", "N", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7],
            xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7"], yticks=[-150, -100, -50, 0, 50, 100,
                                                                                            150],
            over=(0.08, 0.08))
    c.path([fw(0, 0), fw(X1, 0)], color="ink", width=style.AXIS)
    neg = fw.pts(WALK_T, np.minimum(WALK_FWD, 0))
    pos = fw.pts(WALK_T, np.maximum(WALK_FWD, 0))
    c.region([tuple(fw(WALK_T[0], 0)), *map(tuple, neg), tuple(fw(WALK_T[-1], 0))], color="accent")
    c.region([tuple(fw(WALK_T[0], 0)), *map(tuple, pos), tuple(fw(WALK_T[-1], 0))], color="accent")
    fw.curve((WALK_T, WALK_FWD))
    c.text(tuple(fw(0.17, -20)), "backward", pos="center")
    c.text(tuple(fw(0.48, 16)), "forward", pos="center")

    for fr, y0, y1 in ((up, 0, 900), (fw, -150, 150)):
        c.path([fr(WALK_OTHER, y0), fr(WALK_OTHER, y1)], color="ink", width=style.CTRL, dash="dashed")
    c.text(tuple(up(WALK_OTHER, 900)), "right foot lands", pos="above", gap=2)
    up.point(EX_T, EX_UP, r=2.2)
    fw.point(EX_T, EX_FWD, r=2.2)
