"""S14, Chapter 5, fig:tdm-rain. Rain on a car (RAIN of _s14_05a): drops fall straight down at 6.0 m/s with no wind,
and the car moves at 15 m/s. (a) Seen from the ground: the drops fall straight down. (b) Seen from the car: the drops
move 15 m/s back and 6.0 m/s down, v_DC = v_DG + (-v_CG), 16.16 m/s, so the streaks slope 6 down for 15 back. Scale of
the arrows: 0.07 in per m/s.
"""

import math

from _s14_05a import CAR_V, RAIN_V, car_side, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

U = 0.07
DROPS = [(0.2, 1.35), (0.65, 1.55), (1.1, 1.3), (1.5, 1.6), (0.4, 0.95), (0.95, 0.9), (1.4, 1.0)]

ALT = ("Two panels, each with a car seen from the side on a road, facing right, under rain. (a) The rain drops are "
       "short vertical streaks. An open arrow above the car points to the right, marked 15 m/s. An open arrow "
       "beside the drops points down, marked 6.0 m/s. (b) The streaks slope down and to the left, toward the back of "
       "the car. An open arrow points down, marked v_DG. From its head an open arrow points to the left, marked "
       "-v_CG. A coloured open arrow from the tail of the first to the head of the second, down and to the left, is "
       "marked v_DC, 16.2 m/s.")


def scene(c):
    ph.ground(c, -0.2, 2.2, 0.0)
    car_side(c, 0.3, 0.1)


@figure("s14-05-rain", size=(4.6, 2.4), panels=2, alt=ALT)
def rain(a, b):
    scene(a)
    for x, y in DROPS:
        a.path([(x, y), (x, y - 0.14)], color="accent", width=style.CTRL)
    open_arrow(a, (0.3, 0.75), (0.3 + U * CAR_V, 0.75), color="ink", w=0.03, head=0.12)
    a.label((0.3 + U * CAR_V, 0.75), r"15\,\mathrm{m/s}", pos="right", gap=3)
    open_arrow(a, (1.95, 1.6), (1.95, 1.6 - U * RAIN_V), color="ink", w=0.03, head=0.12)
    a.label((1.95, 1.6 - U * RAIN_V / 2), r"6.0\,\mathrm{m/s}", pos="right", gap=6)
    scene(b)
    d = math.hypot(CAR_V, RAIN_V)
    ux, uy = -CAR_V / d, -RAIN_V / d
    for x, y in DROPS[4:]:
        b.path([(x, y), (x + 0.3 * ux, y + 0.3 * uy)], color="accent", width=style.CTRL)
    o = (1.75, 1.75)
    mid = (o[0], o[1] - U * RAIN_V)
    end = (mid[0] - U * CAR_V, mid[1])
    open_arrow(b, o, mid, color="ink", w=0.03, head=0.12)
    b.label((o[0], (o[1] + mid[1]) / 2), r"\mathbf{v}_\text{DG}", pos="right", gap=6)
    open_arrow(b, mid, end, color="ink", w=0.03, head=0.12)
    b.label(((mid[0] + end[0]) / 2, mid[1]), r"-\mathbf{v}_\text{CG}", pos="below", gap=5)
    open_arrow(b, o, end, color="accent", w=0.03, head=0.12)
    b.label(((o[0] + end[0]) / 2, (o[1] + end[1]) / 2), r"\mathbf{v}_\text{DC},\ 16.2\,\mathrm{m/s}",
            pos="above left", color="accent", gap=7)
