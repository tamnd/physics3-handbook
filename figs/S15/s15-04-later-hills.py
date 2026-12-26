"""S15, Chapter 4, fig:cen-later-hills (sec:cen-roller-coaster, the answer to the Predict). Two tracks of half cosine
waves (wave_points of _s15_04a.py) over hatched ground, a cart at rest on the first hill of each. (a) A smooth
track: a dashed line at the start height runs across; the second hill is lower and the cart passes it; the third
hill rises above the line, and a dot marks where the cart stops on its slope and turns back. (b) A real track: the
dashed line of the height the cart can reach falls from hill to hill, and each later hill is lower than the line.
No numbers: the heights are 40, 30 and 46 m in (a), 40, 31 and 24 m in (b), with the line falling 4 m from hill to
hill.
"""

import math

from _s15_04a import wave_points

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.03
A_KNOTS = [(-12, 20), (0, 40), (20, 0), (38, 30), (54, 0), (74, 46), (90, 20)]
B_KNOTS = [(-12, 20), (0, 40), (20, 0), (38, 31), (54, 0), (70, 24), (86, 0)]

ALT = ("Two panels, each a roller coaster track over hatched ground with a small cart at rest on the first hill. (a) "
       "smooth track: a dashed level line marked start height runs across from the top of the first hill. The "
       "second hill is below the line. The third hill rises above the line, and a dot on its slope, at the height "
       "of the line, is marked turns back. (b) real track: a dashed line marked reachable height starts at the "
       "top of the first hill and slopes down to the right. The second and third hills are lower than the first "
       "and stay below the sloping line.")


def track(c, knots):
    ph.ground(c, knots[0][0] * S - 0.05, knots[-1][0] * S + 0.05, 0.0)
    c.path(wave_points(knots, s=S), color="ink", width=style.CURVE)
    ph.cart(c, (0.0, 40 * S), w=0.26, h=0.08, color="muted", k=0.6)


@figure("s15-04-later-hills", size=(5.2, 1.9), panels=2, alt=ALT)
def later_hills(a, b):
    a.caption = "smooth track"
    track(a, A_KNOTS)
    a.path([(0.2, 40 * S), (92 * S, 40 * S)], color="muted", width=style.CTRL, dash="dashed")
    a.text((32 * S, 40 * S + 0.06), "start height", pos="above")
    # the cart stops where the slope of the third hill reaches 40 m: h = 46 (1 - cos(pi t)) / 2 = 40 from x = 54
    t = math.acos(1 - 2 * 40 / 46) / math.pi
    xs = 54 + 20 * t
    a.point((xs * S, 40 * S), r=2.2)
    a.text((64 * S, 35 * S), "turns back", pos="left")
    b.caption = "real track"
    track(b, B_KNOTS)
    b.path([(7 * S, (40 - 4 * 7 / 34) * S), (90 * S, (40 - 4 * 90 / 34) * S)], color="muted", width=style.CTRL,
           dash="dashed")
    b.text((44 * S, (40 - 4 * 44 / 34) * S + 0.08), "reachable height", pos="above")
