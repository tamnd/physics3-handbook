"""M1, Chapter 13, fig:spring-neap. (a) At new and full moon the Sun and the Moon pull along one line and their
bulges add: spring tides. (b) At the quarters they pull at right angles: neap tides. (c) The range of the equilibrium
tide at the equator over a month, sqrt(R_M^2 + R_S^2 + 2 R_M R_S cos 2 phi), with phi the angle from the Sun to the
Moon: from 0.785 m at spring tide to 0.291 m at neap tide."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import Frame, RANGE_MOON, RANGE_SUN, SYNODIC

ALT = ("Left: the Earth with the Sun to the left and the Moon on the right, in one line; the two bulges lie along "
       "the same line and add. Middle: the Moon a quarter of the way round, at right angles to the line to the Sun; "
       "the bulges lie across each other and partly cancel. Right: the range of the tide over a month goes up and down "
       "twice, from about 0.79 metres at new and full moon to 0.29 metres at the quarters.")


def oval(c, ang, e, k):
    pts = []
    for i in range(181):
        th = 2 * math.pi * i / 180
        r = 1 + e / 2 * (3 * math.cos(th - ang) ** 2 - 1)
        pts.append((r * math.cos(th), r * math.sin(th)))
    c.path(pts, color="accent", width=style.CTRL, closed=True, fill=tint("accent", k))


def scene(c, moon_ang):
    oval(c, moon_ang, 0.32, 0.82)
    oval(c, 0.0, 0.15, 0.7)
    c.circle((0, 0), 0.75, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.arrow((-3.0, 0.0), (-2.05, 0.0), color="ink", width=style.CTRL)
    c.label((-2.55, 0.0), "Sun", pos="above", math=False, gap=3)
    m = (2.1 * math.cos(moon_ang), 2.1 * math.sin(moon_ang))
    c.circle(m, 0.17, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    c.label(m, "Moon", pos="below" if moon_ang == 0 else "right", math=False, gap=9)


def total(phi):
    return math.sqrt(RANGE_MOON ** 2 + RANGE_SUN ** 2 + 2 * RANGE_MOON * RANGE_SUN * math.cos(2 * phi))


@figure("m1-13-spring-neap", size=(FULL, 2.2), panels=3, ratios=(1.15, 1.15, 1.9), share=False, alt=ALT)
def springneap(a, b, c):
    scene(a, 0.0)
    a.caption = "spring tide"
    scene(b, math.pi / 2)
    b.caption = "neap tide"
    f = Frame(c, (0, SYNODIC), (0, 1.0), (0.0, 0.0, 4.0, 2.3))
    f.axes(xlabel="t\\,(\\mathrm{d})", ylabel="\\text{range}\\,(\\mathrm{m})", xticks=[0, 7, 14, 21, 28],
           yticks=[0.2, 0.4, 0.6, 0.8])
    c.curve(f.fn(lambda t: total(2 * math.pi * t / SYNODIC), 0, SYNODIC, 300))
    for t, w in ((SYNODIC / 2, "full"), (SYNODIC, "new")):
        c.label(f(t, total(2 * math.pi * t / SYNODIC)), w, pos="above", math=False, gap=3)
    c.caption = "the range over a month"
    assert abs(total(0) - 0.785) < 0.001 and abs(total(math.pi / 2) - 0.291) < 0.001
