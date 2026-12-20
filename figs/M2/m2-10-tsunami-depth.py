"""M2, Chapter 10, fig:dsp-tsunami-depth. The speed sqrt(g h) of a long wave against the depth h of the water.
(a) Over the ocean, h from 0 to 6000 m: 198 m/s (713 km/h) at 4000 m. (b) Near the coast, h from 0 to 100 m: 31.3 m/s at
100 m and 9.9 m/s at 10 m."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import G, V_TSUNAMI

ALT = ("The speed of a tsunami against the depth of the water. Left: over the deep ocean, from 0 to 6000 metres. The "
       "speed rises as the square root of the depth, to 198 metres per second, or 713 kilometres per hour, at "
       "4000 metres. Right: near the coast, from 0 to 100 metres. The speed is 31.3 "
       "metres per second at 100 metres and 9.9 metres per second at 10 metres.")


def panel(c, hmax, ymax, xt, yt, marks):
    f = ph.Frame(c, (0, hmax), (0, ymax), box=(0, 0, 3.5, 2.6))
    f.axes("h", "v", "m", "m/s", xticks=xt, yticks=yt, over=0.25)
    f.curve(lambda h: math.sqrt(G * h), 0, hmax, n=300)
    for h, lab, pos in marks:
        v = math.sqrt(G * h)
        f.point(h, v, color="ink", r=2.0)
        c.path([f(h, 0), f(h, v)], color="mutedtext", width=style.CONSTR, dash="dotted")
        c.label(f(h, v), lab, pos=pos, gap=4)


@figure("m2-10-tsunami-depth", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def tsunami(a, b):
    panel(a, 6000, 260, (0, 2000, 4000, 6000), (0, 100, 200), ((4000, "198\\ \\mathrm{m/s}", "above left"),))
    a.caption = "the open ocean"
    panel(b, 100, 35, (0, 50, 100), (0, 10, 20, 30), ((10, "9.9\\ \\mathrm{m/s}", "right"),
                                                     (100, "31.3\\ \\mathrm{m/s}", "above left")))
    b.caption = "near the coast"
    assert round(V_TSUNAMI) == 198
