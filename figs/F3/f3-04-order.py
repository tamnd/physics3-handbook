"""F3, Chapter 4, fig:mul-order. One triangle, cut into strips in the two orders of integration.

The right triangle has the legs b = 2 along x and h = 1 along y (drawing units; only b and h are labelled), and the
slanted side y = h(1 - x/b). (a) A strip at fixed x = 0.6 b of width dx = 0.12 (accent) runs from y = 0 to the slanted
side, which it meets at y = 0.4 h; x goes from 0 to b. (b) A strip at fixed y = 0.4 h of height dy = 0.12 (accent) runs
from x = 0 to x = b(1 - y/h) = 0.6 b; y goes from 0 to h. The two strips meet the slanted side at the same point
(asserted), and the strips of both orders add up to the area bh/2 (asserted with 400 strips each). The moving figure
interactive/integration-order lets the reader drag the strip and adds two other shapes.
"""

from phb.figlib import FULL, figure, style, tint

B, H = 2.0, 1.0
XS, YS, W = 0.6 * B, 0.4 * H, 0.12          # the two strips and their width


def top(x):
    return H * (1 - x / B)


def right(y):
    return B * (1 - y / H)


assert abs(top(XS) - YS) < 1e-12 and abs(right(YS) - XS) < 1e-12
N = 400
assert abs(sum(top((i + 0.5) * B / N) * B / N for i in range(N)) - B * H / 2) < 1e-12
assert abs(sum(right((i + 0.5) * H / N) * H / N for i in range(N)) - B * H / 2) < 1e-12

ALT = ("Two copies of a right triangle with the legs b along x and h along y, shaded light grey. (a) A thin "
       "vertical strip at a fixed x runs from the x axis up to the slanted side; its width is d x. A note says y "
       "from 0 to h times 1 minus x over b, and an arrow under the x axis says x from 0 to b. (b) A thin horizontal "
       "strip at a fixed y runs from the y axis across to the slanted side; its height is d y. A note says x from 0 "
       "to b times 1 minus y over h, and an arrow beside the y axis says y from 0 to h.")


def triangle(c, xt, yt):
    """The axes, with the ticks xt and yt (pairs of a value and its label), and the shaded triangle."""
    c.axes(0, B + 0.25, 0, H + 0.25, xticks=[t for t, _ in xt], yticks=[t for t, _ in yt],
           xticklabels=[s for _, s in xt], yticklabels=[s for _, s in yt], over=0.25)
    c.polygon([(0, 0), (B, 0), (0, H)], fill=tint("ink", 0.88), width=style.VECTOR)


@figure("f3-04-order", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.3), share=True, alt=ALT)
def order(a, b):
    triangle(a, [(XS, "x"), (B, "b")], [(H, "h")])
    x0, x1 = XS - W / 2, XS + W / 2
    a.polygon([(x0, 0), (x1, 0), (x1, top(x1)), (x0, top(x0))], fill=tint("accent", 0.45), color="accent",
              width=style.VECTOR)
    a.label((XS, top(x0)), "\\mathrm{d}x", pos="above", color="accent", gap=3)
    a.text((XS, 0.98), "$y$ from 0 to $h(1 - x/b)$", pos="above", color="accent")
    a.path([(0, -0.34), (B, -0.34)], color="ink", width=style.CTRL, arrow="<->")
    a.text((B / 2, -0.34), "$x$ from 0 to $b$", pos="below", gap=2)
    a.caption = "strips at fixed $x$"

    triangle(b, [(B, "b")], [(YS, "y"), (H, "h")])
    y0, y1 = YS - W / 2, YS + W / 2
    b.polygon([(0, y0), (right(y0), y0), (right(y1), y1), (0, y1)], fill=tint("accent", 0.45), color="accent",
              width=style.VECTOR)
    b.label((right(y0), YS), "\\mathrm{d}y", pos="right", color="accent", gap=3)
    b.text((XS + 0.35, 0.98), "$x$ from 0 to $b(1 - y/h)$", pos="above", color="accent")
    b.path([(-0.42, 0), (-0.42, H)], color="ink", width=style.CTRL, arrow="<->")
    b.text((-0.5, H / 2), "$y$ from 0 to $h$", pos="left", gap=2)
    b.caption = "strips at fixed $y$"
