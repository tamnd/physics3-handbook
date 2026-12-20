"""M1, Chapter 13, fig:two-bulges. (a) The equilibrium tide of the Moon: the surface of an ocean over the whole Earth
is r = R + (H/2)(3 cos^2 theta - 1), with theta the angle from the line to the Moon; H is 0.36 m, drawn about 10^6
times too large. (b) The height of the sea at a point on the equator as the Earth turns under the bulges, over two
lunar days of 24.84 h: two highs and two lows each lunar day, a range of 3H/2 = 0.54 m."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import Frame, H_MOON, LUNAR_DAY, RANGE_MOON

ALT = ("Left: the Earth as a circle, and round it the surface of the sea drawn as an oval much larger than in truth, "
       "with one bulge toward the Moon on the right and one on the far side. Right: the height of the sea at a "
       "point on the equator over two days, a wave with two highs and two lows each 24.8 hours, between plus 0.36 "
       "and minus 0.18 metres.")

E = 0.16   # the drawn size of H, in Earth radii


@figure("m1-13-two-bulges", size=(4.6, 2.3), panels=2, ratios=(1, 2.1), share=False, alt=ALT)
def bulges(a, b):
    pts = []
    for i in range(241):
        th = 2 * math.pi * i / 240
        r = 1 + E / 2 * (3 * math.cos(th) ** 2 - 1)
        pts.append((r * math.cos(th), r * math.sin(th)))
    a.path(pts, color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.85))
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    a.arrow((1.3, 0.0), (2.1, 0.0), color="ink", width=style.CTRL)
    a.label((1.3, -0.42), "to the Moon", pos="right", math=False, gap=0)
    a.caption = "the bulges, much enlarged"
    w = LUNAR_DAY * 24
    f = Frame(b, (0, 2 * w), (-0.25, 0.42), (0.0, 0.0, 6.0, 2.3))
    f.axes(xlabel="t\\,(\\mathrm{h})", ylabel="h\\,(\\mathrm{m})", xticks=[0, 12, 24, 36, 48],
           yticks=[-0.2, 0.0, 0.2, 0.4], xat=-0.25)
    b.curve(f.fn(lambda t: H_MOON / 2 * (3 * math.cos(2 * math.pi * t / w) ** 2 - 1), 0, 2 * w, 400))
    for y in (H_MOON, -H_MOON / 2):
        b.path([f(0, y), f(2 * w, y)], color="muted", width=style.CTRL, dash="dashed")
    b.caption = "the height at the equator"
    assert abs(H_MOON - 0.359) < 0.001 and abs(RANGE_MOON - 0.538) < 0.001
