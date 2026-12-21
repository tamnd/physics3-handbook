"""F3, Chapter 7, fig:lsi-srtm-track. A simulated GPS and barometer track up Nui Ba Den, on the SRTM map.

(a) The heights of data/F3/elevation-hill as grey bands every 100 m (darker is higher), in km from the top, with the
route of the simulated walk (_f3_07: a smooth curve through eight waypoints, from the plain in the south-east to the
top), in the accent colour. (b) The height against the distance along the route: from the map
along the true route (grey) and from the simulated barometer (accent dots, every 10th fix). The walk has 597 fixes over
2.98 km; the map gives 36.9 m at the start and 969 m at the top, a rise of 932.1 m (asserted).
"""

import numpy as np
from _f3_05 import shade
from _f3_07 import BARO_H, HGRID, TRUE_H, TRUE_XY, XS, YS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = np.r_[0, np.cumsum(np.hypot(*np.diff(TRUE_XY, axis=0).T))] / 1000
assert len(TRUE_XY) == 597 and round(S[-1], 2) == 2.98
assert round(TRUE_H[0], 1) == 36.9 and TRUE_H[-1] == 969.0 and round(TRUE_H[-1] - TRUE_H[0], 1) == 932.1
IX = np.flatnonzero((XS >= -1500) & (XS <= 2400))[::2]
JY = np.flatnonzero((YS >= -2300) & (YS <= 1000))[::2]
GRID = (XS[IX] / 1000, YS[JY] / 1000, HGRID[np.ix_(JY, IX)])
BOX = (XS[IX[0]] / 1000, XS[IX[-1]] / 1000, YS[JY[0]] / 1000, YS[JY[-1]] / 1000)

ALT = ("(a) A grey map of the south-east side of a hill, darker toward the top at the upper left, with contour lines "
       "every 100 metres. A route starts on the flat plain at the lower right and climbs in long bends to the top. "
       "The route is drawn in the accent colour. (b) A graph of the height "
       "against the distance along the route, from about 37 metres at the start to 969 metres at 2.98 kilometres. "
       "It rises slowly at first and then steeply. The dots of the barometer lie on the curve of the map.")


@figure("f3-07-srtm-track", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def srtm_track(a, b):
    x0, x1, y0, y1 = BOX
    shade(a, GRID, list(range(100, 901, 100)), light=0.97, dark=0.55, width=style.CONSTR)
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    a.path(TRUE_XY / 1000, color="accent", width=style.CURVE)
    a.point(TRUE_XY[0] / 1000, color="ink")
    a.text(TRUE_XY[0] / 1000 + (0.1, 0.12), "start", pos="above", size="footnotesize", halo=True)
    a.point((0, 0), color="ink")
    a.text((0.1, 0.1), "top", pos="above right", size="footnotesize", halo=True)
    for k in (-2, -1, 0, 1, 2):
        if x0 <= k <= x1:
            a.tick((k, y0), (0, 1))
            a.label((k, y0), f"{k}", pos="below", size="footnotesize", gap=2.6, tick=True)
        if y0 <= k <= y1:
            a.tick((x0, k), (1, 0))
            a.label((x0, k), f"{k}", pos="left", size="footnotesize", gap=2.6, tick=True)
    a.label(((x0 + x1) / 2, y0 - 0.6), r"x\ (\mathrm{km})", pos="center", size="footnotesize")
    a.label((x0 - 0.75, (y0 + y1) / 2), r"y\ (\mathrm{km})", pos="center", size="footnotesize")
    a.caption = "the route on the map"

    f = ph.Frame(b, (0, 3.0), (0, 1000), box=(0, 0, 2.8, 2.0))
    f.axes("s", "h", "km", "m", xticks=[0, 1, 2, 3], yticks=[0, 250, 500, 750, 1000])
    f.curve((S, TRUE_H), color="muted", width=style.CURVE)
    for s, h in zip(S[::10], BARO_H[::10]):
        b.point(f(s, h), color="accent", r=0.9)
    b.caption = "the height along the route"
