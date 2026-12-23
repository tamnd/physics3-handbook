"""S14, Chapter 11, fig:drg-exr-wind (exr:drg-wind). A cyclist crouched low (cyclist of _s14_11a.py) rides to the right
at 9.0 m/s along a level road (WD_V of _s14_11c.py). (a) Still air. (b) A head wind of 3.0 m/s, blowing to the left.
(c) A tail wind of 3.0 m/s, blowing to the right. Her velocity is an open arrow above her, the wind a dashed arrow
above that. No forces: the problem asks the reader to draw the drag.
"""

from _s14_02a import open_arrow
from _s14_11a import cyclist
from _s14_11c import WD_REL, WD_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert WD_V == 9.0 and WD_REL["head"] == 12.0 and WD_REL["tail"] == 6.0
K = 0.10                 # units of the drawing for each m/s of the arrows

ALT = ("Three panels. In each, a cyclist crouches low on a racing bicycle on a level road and rides to the right. An "
       "open arrow above her points to the right, marked 9.0 m/s. (a) Still air, with no other arrow. (b) A dashed "
       "arrow above the open arrow points to the left, marked wind 3.0 m/s. (c) A dashed arrow above the open arrow "
       "points to the right, marked wind 3.0 m/s.")


@figure("s14-11-exr-wind", size=(5.2, 1.85), panels=3, share=True, alt=ALT)
def wind(a, b, c):
    for p, cap, w in ((a, "still air", 0), (b, "head wind", -1), (c, "tail wind", 1)):
        p.caption = cap
        ph.ground(p, -0.7, 0.8, 0.0)
        cyclist(p, (0.0, 0.0), pose="crouched")
        y = 1.2
        open_arrow(p, (-0.45, y), (-0.45 + K * WD_V, y), color="ink", w=0.03, head=0.12)
        p.text((-0.45 + K * WD_V / 2, y + 0.06), "9.0 m/s", pos="above", gap=3)
        if w:
            y2, x0 = 1.68, -0.45 + K * WD_V / 2
            p.arrow((x0 - w * K * 1.5, y2), (x0 + w * K * 1.5, y2), color="ink", width=style.VECTOR,
                    dash="dashed")
            p.text((x0, y2 + 0.04), "wind 3.0 m/s", pos="above", gap=3)
        p.view(-0.75, 0.85, -0.1, 2.0)
