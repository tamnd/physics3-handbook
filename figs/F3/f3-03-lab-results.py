"""F3, Chapter 3, fig:itg-lab-results. The simulated readings of @lab:itg-rubber-band and the loop between them.

(a) The force F = m g against the stretch on the way up (BAND_UP, filled dots) and on the way down (BAND_DOWN, open
circles), joined by straight lines as the trapezoid rule joins them; the loop between the two lines is shaded. The
works are 1.7226 J in and 1.3597 J out (asserted in _f3_03). (b) The loop cut into eight strips between neighbouring
loads, each of the height h = 1.962 N across the force axis: the area of each strip, h times the mean of its two
widths, as a bar against the force at the middle of the strip. The bars add to 0.3630 J (asserted), and the two
largest lie between 3.9 and 7.8 N.
"""

import numpy as np
from _f3_03 import BAND_DOWN, BAND_UP, FORCE, W_IN, W_OUT

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H = FORCE[1]
GAP = (BAND_DOWN - BAND_UP) / 100                               # the width of the loop at each load (m)
STRIP = H * (GAP[1:] + GAP[:-1]) / 2 * 1000                     # the area of each strip (mJ)
MID = (FORCE[1:] + FORCE[:-1]) / 2
assert np.allclose(STRIP, H * 10 * np.array([1.8, 2.95, 3.35, 3.2, 2.75, 2.25, 1.6, 0.6]), atol=1e-9)
assert abs(STRIP.sum() / 1000 - 0.3630) < 5e-5 and abs(W_IN - W_OUT - STRIP.sum() / 1000) < 1e-9
assert set(np.argsort(STRIP)[-2:]) == {2, 3} and abs(FORCE[2] - 3.924) < 1e-9 and abs(FORCE[4] - 7.848) < 1e-9

ALT = ("Simulated readings, two graphs. (a) The force F in newtons, from 0 to 16, against the stretch x in "
       "centimetres, from 0 to 24. Nine filled dots, the way up, climb from the origin to 15.7 newtons at 24 "
       "centimetres. Nine open circles, the way down, start 1 centimetre to the right of the origin and lie to the "
       "right of the filled dots, by up to 3.4 centimetres in the middle, and meet them at the top. Straight lines "
       "join each set, and the loop between the two lines is shaded. (b) Eight bars, the areas of the strips of the "
       "loop in millijoules, against the force at the middle of each strip, from 1 to 15 newtons. They rise from 35 "
       "millijoules to 66 and 63 millijoules at 4.9 and 6.9 newtons, and fall to 12 millijoules at 14.7 newtons. "
       "A note says the bars add to 0.363 joules.")


@figure("f3-03-lab-results", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0, 26), (0, 17), box=(0, 0, 2.8, 2.3))
    f.axes("x", "F", "cm", "N", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 5, 10, 15], over=0.2)
    up, dn = f.pts(BAND_UP, FORCE), f.pts(BAND_DOWN, FORCE)
    a.region(np.vstack([up, dn[::-1]]), color="accent")
    a.path(up, color="accent", width=style.CURVE)
    a.path(dn, color="accent", width=style.CURVE)
    for p in up:
        a.point(p, r=2.0)
    for p in dn[:-1]:                                         # the top reading is shared
        a.point(p, r=2.0, hollow=True)
    a.text(f(6.5, 10.5), "up", pos="center", size="footnotesize")
    a.text(f(17.5, 4.0), "down", pos="center", size="footnotesize")
    a.text(f(1, 16.2), "simulated readings", pos="right", size="footnotesize", gap=0)
    a.caption = "force against stretch"

    g = ph.Frame(b, (0, 17), (0, 75), box=(0, 0, 2.8, 2.3))
    g.axes("F", "\\Delta W", "N", "mJ", xticks=[0, 4, 8, 12, 16], yticks=[0, 20, 40, 60], over=0.2)
    w = 0.42 * H
    for m, s in zip(MID, STRIP, strict=True):
        b.polygon([g(m - w, 0), g(m + w, 0), g(m + w, s), g(m - w, s)], fill=tint("accent", 0.65), color="accent",
                  width=style.CTRL)
    b.text(g(16.5, 70), "sum 0.363 J", pos="left", size="footnotesize", gap=0)
    b.caption = "the strips of the loop"
