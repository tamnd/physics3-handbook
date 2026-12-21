"""F3, Chapter 4, fig:mul-parabola-limits. The plate under a parabola, cut into strips in the two orders.

The plate lies under y = h(1 - x^2/b^2) for x from -b to b (b = h = 1 in drawing units; only b and h are labelled),
shaded light grey, inside the dotted box 2b by h. (a) A strip at fixed x = 0.45 b, of width 0.1 b (darker grey), from
y = 0 to the parabola. (b) A strip at fixed y = 0.5 h, of height 0.1 h (accent), between the two branches x = +-b
sqrt(1 - y/h) = +-0.707 b, with dashed lines down to its two ends on the x axis, labelled there. The area, by the
midpoint rule with 100000 strips in each order, is 4bh/3, two thirds of the box (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

B, H = 1.0, 1.0
XS, YS, W = 0.45, 0.5, 0.1                  # the two strips and their width


def top(x):
    return H * (1 - x ** 2 / B ** 2)


def half(y):
    return B * np.sqrt(1 - y / H)


N = 100000
AX = np.sum(top(-B + (np.arange(N) + 0.5) * 2 * B / N)) * 2 * B / N
AY = np.sum(2 * half((np.arange(N) + 0.5) * H / N)) * H / N
assert abs(AX - 4 * B * H / 3) < 1e-6 and abs(AY - 4 * B * H / 3) < 1e-6
assert abs(AX / (2 * B * H) - 2 / 3) < 1e-6 and round(float(half(YS)), 3) == 0.707

ALT = ("Two copies of a plate under a parabola that rises from the x axis at minus b to the height h at x = 0 and "
       "comes down again at b, shaded light grey, inside a dotted box 2 b wide and h high. A note says the area is "
       "4 b h over 3, two thirds of the box. (a) A thin vertical strip at a fixed x runs from the x axis up to the "
       "parabola. (b) A thin horizontal strip at a fixed y runs across the plate from the left branch of the parabola "
       "to the right branch; dashed lines drop from its ends to the x axis, at minus and plus b times the root of 1 "
       "minus y over h.")


def plate(c, ticks):
    c.axes(-B - 0.25, B + 0.25, 0, H + 0.12, xticks=[t for t, _ in ticks], yticks=(),
           xticklabels=[s for _, s in ticks], over=0.25, xlabel="x", ylabel="y")
    xs = np.linspace(-B, B, 121)
    c.path(np.stack([xs, top(xs)], axis=1), color="ink", width=style.VECTOR, closed=True, fill=tint("ink", 0.88))
    c.path([(-B, 0), (-B, H), (B, H), (B, 0)], color="ink", width=style.CTRL, dash="dotted")


@figure("f3-04-parabola-limits", size=(FULL, 2.1), panels=2, share=True, alt=ALT)
def parabola_limits(a, b):
    plate(a, [(-B, "-b"), (XS, "x"), (B, "b")])
    xs = np.linspace(XS - W / 2, XS + W / 2, 11)
    a.polygon(np.vstack([[(XS - W / 2, 0), (XS + W / 2, 0)], np.stack([xs, top(xs)], axis=1)[::-1]]),
              fill=tint("ink", 0.55), width=style.VECTOR)
    a.path([(B + 0.12, 0), (B + 0.12, H)], color="ink", width=style.CTRL, arrow="<->")
    a.label((B + 0.12, H / 2), "h", pos="right", gap=2)
    a.text((0, -0.3), "area $4bh/3$, two thirds of the box", pos="below")
    a.caption = "a strip at fixed $x$"

    plate(b, [])
    ys = np.linspace(YS - W / 2, YS + W / 2, 11)
    right = np.stack([half(ys), ys], axis=1)
    left = np.stack([-half(ys), ys], axis=1)
    b.polygon(np.vstack([right, left[::-1]]), fill=tint("accent", 0.45), color="accent", width=style.VECTOR)
    e = float(half(YS))
    for s in (-1, 1):
        b.helper((s * e, YS), (s * e, 0))
        b.label((s * e, 0), f"{'-' if s < 0 else '+'}b\\sqrt{{1 - y/h}}", pos="below", color="accent", gap=3)
    b.caption = "a strip at fixed $y$"
