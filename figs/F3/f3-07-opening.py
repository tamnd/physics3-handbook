"""F3, Chapter 7, fig:lsi-opening. Two routes up one hill, and the work of gravity along each.

(a) The hill h = H0 cos^2(pi r / (2 R)) of _f3_07 (H0 = 120 m, R = 800 m) as grey bands every 20 m with contour lines,
in km: the steep route goes straight north from the foot S to the top T (0.811 km along the ground), and the easy
route winds 1.25 times round the hill (3.31 km). (b) The running work of gravity on a walker of 70 kg, the sum of
-m g dh along each route, against the distance walked along the ground. Both end at -m g H0 = -82.4 kJ (asserted in
_f3_07), the steep route after 0.81 km and the easy one after 3.31 km.
"""

import numpy as np
from _f3_05 import line_with_arrow, sample, shade
from _f3_07 import H0, ROUTES, W_GRAVITY, hill, lengths, running_gravity_work

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-0.95, 0.95, -0.95, 0.95)
GRID = sample(lambda x, y: hill(1000 * x, 1000 * y), BOX, n=120)
LEVELS = [20, 40, 60, 80, 100]
WK = {k: running_gravity_work(p) / 1000 for k, p in ROUTES.items()}
SK = {k: lengths(p)[1] / 1000 for k, p in ROUTES.items()}
assert round(SK["steep"][-1], 2) == 0.81 and round(SK["easy"][-1], 2) == 3.31
assert all(round(w[-1], 1) == round(W_GRAVITY / 1000, 1) == -82.4 for w in WK.values())
assert H0 == 120.0

ALT = ("(a) A map of a round hill seen from above, shaded in grey, darker toward the top, with contour lines every 20 "
       "metres. Two routes start at the same point S at the south foot and end at the top T. The steep route is a "
       "straight line north to the top. The easy route, in the accent colour, winds round the hill one and a quarter "
       "times as a spiral before it reaches the top. (b) A graph of the work of gravity in kilojoules against the "
       "distance walked in kilometres. Both curves start at zero and go down. The steep route reaches minus 82.4 "
       "kilojoules after 0.81 kilometres; the easy route falls slowly and reaches the same value, minus 82.4 "
       "kilojoules, after 3.31 kilometres. A dashed line marks this value.")


@figure("f3-07-opening", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def opening(a, b):
    shade(a, GRID, LEVELS, light=0.97, dark=0.6, width=style.CONSTR)
    e = ROUTES["easy"][:, :2] / 1000
    s = ROUTES["steep"][:, :2] / 1000
    line_with_arrow(a, s, color="ink", width=style.CURVE, at=0.45, head=0.05)
    line_with_arrow(a, e, color="accent", width=style.CURVE, at=0.2, head=0.05)
    a.point(s[0], "S", pos="below", color="ink")
    a.point((0, 0), "T", pos="above right", color="ink")
    a.text((0.07, -0.42), "steep", pos="right", size="footnotesize", halo=True)
    a.text((0.78, -0.62), "easy", pos="center", size="footnotesize", color="accent", halo=True)
    ph.dimension(a, (0.55, -0.92), (0.95, -0.92), r"400\,\mathrm{m}", offset=0.0)
    a.caption = "two routes, top view"

    f = ph.Frame(b, (0, 3.5), (-90, 0), box=(0, 0, 3.4, 2.3))
    f.axes("s", "W", "km", "kJ", xticks=[0, 1, 2, 3], yticks=[-80, -60, -40, -20, 0])
    f.curve((SK["steep"], WK["steep"]), color="ink", width=style.CURVE)
    f.curve((SK["easy"], WK["easy"]), color="accent", width=style.CURVE)
    b.path([f(0, W_GRAVITY / 1000), f(3.5, W_GRAVITY / 1000)], color="muted", width=style.CONSTR, dash="dashed")
    b.label(f(1.6, W_GRAVITY / 1000), r"-mgH_0", pos="above", size="footnotesize", gap=3)
    b.text(f(0.55, -45), "steep", pos="right", size="footnotesize", halo=True)
    b.text(f(1.7, -22), "easy", pos="above", size="footnotesize", color="accent", halo=True)
    b.caption = "the work of gravity"
