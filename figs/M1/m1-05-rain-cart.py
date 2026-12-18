"""M1, Chapter 5, fig:rain-cart. An open cart in vertical rain: m v stays the same, so the cart slows down."""

import random

from phb.figlib import FULL, figure, style, tint

from _m1_05 import RAIN_M0, RAIN_MU, RAIN_V0, Frame, cart, ground, rain_v

ALT = ("Left: an open cart of 2.0 kg rolls to the right at 0.50 m/s through rain that falls straight down. Right: "
       "its speed against time over 600 s. The speed falls along a smooth curve and reaches half, 0.25 m/s, "
       "after 200 s, when the cart holds 2.0 kg of water.")


@figure("m1-05-rain-cart", size=(FULL, 2.3), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def rain(a, b):
    ground(a, 0.0, 4.2, 0.0)
    cart(a, 1.0, 0.0, w=1.9, h=0.7, color="series1")
    a.polygon([(1.15, 0.92), (1.15, 1.05), (2.75, 1.05), (2.75, 0.92)], color=None, fill=tint("series2", 0.5))
    rng = random.Random(7)
    for _ in range(16):
        x, y = 0.2 + 3.8 * rng.random(), 1.4 + 1.6 * rng.random()
        a.segment((x, y), (x, y - 0.25), color="series2", width=style.CTRL)
    a.arrow((1.5, -0.45), (2.6, -0.45), color="series1", label="v", pos="right")
    a.caption = "the cart in the rain"
    f = Frame(b, (0, 600), (0, 0.55), (0, 0, 6.0, 3.3))
    f.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[100 * i for i in range(1, 7)], yticks=[0.1, 0.2, 0.3, 0.4, 0.5])
    b.curve(f.fn(rain_v, 0, 600), color="series1")
    t2 = RAIN_M0 / RAIN_MU
    b.helper(f(t2, 0), f(t2, rain_v(t2)))
    b.helper(f(0, rain_v(t2)), f(t2, rain_v(t2)))
    b.point(f(t2, rain_v(t2)), color="series1")
    b.point(f(0, RAIN_V0), color="series1")
    b.label(f(t2, rain_v(t2)), "m = 2 m_0", pos="above right")
    b.caption = "the speed against time"
