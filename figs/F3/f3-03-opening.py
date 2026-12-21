"""F3, Chapter 3, fig:itg-opening. A rubber band stretched by bottles of water, and the work as the area.

(a) The band on a hook with a bottle that stretches it by x. (b) The force F = m g against the stretch for the loads
of the lab, 0 to 1.60 kg in steps of 0.20 kg, on the way up (BAND_UP of _f3_03). Straight lines join the readings, so
the shaded area is the trapezoid rule on them, 1.7226 J (asserted in _f3_03), the "about 1.7 J" of the text.
"""

import numpy as np
from _f3_03 import BAND_UP, BODY, FORCE, W_IN

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(W_IN - 1.72) < 0.01 and abs(FORCE[-1] - 15.696) < 1e-9

ALT = ("(a) A rubber band hangs from a hook under a ceiling, and a bottle of water hangs from its lower end. A dashed "
       "line marks where the lower end of the band was with no bottle, and a double arrow x marks how far the bottle "
       "has pulled it down. (b) A graph of the force F in newtons, from 0 to about 16, against the stretch x in "
       "metres, from 0 to 0.24. Nine dots, joined by straight lines, climb from the origin to about 16 newtons at "
       "0.24 metres, a little less steeply in the middle and more steeply near the end. The area under the line is "
       "shaded and labelled W.")


@figure("f3-03-opening", size=(FULL, 2.4), panels=2, ratios=(0.42, 1.0), share=False, alt=ALT)
def opening(a, b):
    ph.ceiling(a, -0.45, 0.45, 2.5)
    a.segment((0, 2.5), (0, 2.3), width=style.CURVE)
    a.arc((0, 2.2), 0.1, 180, 450, width=style.CURVE)
    a.rounded_rect(-0.05, 1.0, 0.05, 2.12, 0.05, color="ink", width=1.4)
    neck = [(-0.05, 0.98), (0.05, 0.98), (0.05, 0.82), (0.2, 0.66), (0.2, 0.0), (-0.2, 0.0), (-0.2, 0.66),
            (-0.05, 0.82)]
    a.polygon(neck, fill=BODY)
    a.segment((-0.3, 1.6), (0.3, 1.6), color="muted", width=style.CTRL, dash="dashed")
    ph.dimension(a, (0.32, 1.6), (0.32, 1.0), label="x", offset=0.0)
    a.caption = "band and bottle"

    f = ph.Frame(b, (0, 0.26), (0, 17), box=(0, 0, 3.4, 2.0))
    f.axes("x", "F", "m", "N", xticks=[0, 0.05, 0.10, 0.15, 0.20, 0.25], yticks=[0, 5, 10, 15], grid=False)
    xs = BAND_UP / 100
    pts = f.pts(xs, FORCE)
    b.region([f(0, 0), *pts, f(xs[-1], 0)])
    b.path(pts, color="accent", width=style.CURVE)
    f.errorbars(xs, FORCE, r=2.0)
    b.label(f(0.17, 4.5), "W", size="large")
    b.caption = "force against stretch"
