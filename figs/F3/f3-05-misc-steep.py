"""F3, Chapter 5, fig:grd-misc-steep. Close contour lines mean a large gradient, not a large value.

Two maps at one scale, 100 m by 100 m, with contour lines every 2 m. (a) High ground on the side of a mountain,
h = 1999.5 m + 0.05 x + 0.0002 (y - 50 m)^2 / m: the heights are near 2000 m, the lines 2000, 2002 and 2004 m are
about 40 m apart, and the gradient at the point A = (50, 50) m is 0.05 (asserted). (b) A dune on a beach,
h = 12 m exp(-r^2/w^2) with w = 25 m and r the distance from the middle: the heights are at most 12 m, and the lines
2, 4, 6, 8 and 10 m are 5 to 7 m apart (asserted); the gradient at B, 15 m from the middle, is 0.40, eight times the
gradient at A (asserted).
"""

import math

from _f3_05 import contours, grad, level_label, sample

from phb.figlib import FULL, figure, style

W = 25.0


def high(x, y):
    return 1999.5 + 0.05 * x + 0.0002 * (y - 50.0) ** 2


def dune(x, y):
    return 12.0 * math.exp(-((x - 50.0) ** 2 + (y - 50.0) ** 2) / W**2)


A, B = (50.0, 50.0), (65.0, 50.0)
GA, GB = math.hypot(*grad(high, *A)), math.hypot(*grad(dune, *B))
assert abs(GA - 0.05) < 1e-6 and round(GB, 2) == 0.40 and round(GB / GA) == 8
RADII = [W * math.sqrt(math.log(12.0 / h)) for h in (2, 4, 6, 8, 10)]
assert all(4.8 < RADII[k] - RADII[k + 1] < 7.3 for k in range(4))

ALT = ("Two contour maps at one scale, 100 metres on each side, with contour lines every 2 metres. (a) High ground "
       "on the side of a mountain: three gently curved lines, labelled 2000, 2002 and 2004 metres, run from the "
       "bottom to the top about 40 metres apart. The point A in the middle has the gradient 0.05. (b) A dune on a "
       "beach, at most 12 metres high: five closed rings, labelled 2 to 10 metres, crowd round the middle, 5 to "
       "7 metres apart. The point B, 15 metres from the middle, has the gradient 0.40, eight times as much.")


def panel(c, f, levels, near, point, name, value):
    c.path([(0, 0), (100, 0), (100, 100), (0, 100)], color="ink", width=style.CONSTR, closed=True)
    lines = contours(c, sample(f, (0, 100, 0, 100), n=120), levels, color="ink", width=style.CTRL)
    for lev, p in zip(levels, near, strict=True):
        level_label(c, lines[lev], f"{lev:g}", p)
    c.point(point)
    c.label(point, name, pos="below", gap=3)
    c.label(point, value, pos="right", color="accent", size="footnotesize", gap=4, halo=True)
    c.path([(0, -12), (20, -12)], color="ink", width=style.VECTOR)
    c.text((10, -12), "20 m", pos="below", size="footnotesize", gap=2)
    c.view(-5, 105, -24, 104)


@figure("f3-05-misc-steep", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def steep(a, b):
    panel(a, high, [2000, 2002, 2004], [(10, 85), (50, 85), (90, 85)], A, r"\mathrm{A}",
          r"\lvert \nabla h \rvert = 0.05")
    a.caption = "high ground, $h$ near 2000 m"
    s, d = math.sqrt(0.5), [RADII[k] for k in range(5)]
    near = [(50 - s * d[0], 50 + s * d[0]), (50 - s * d[1], 50 - s * d[1]), (50 - s * d[2], 50 + s * d[2]),
            (50 - s * d[3], 50 - s * d[3]), (50 - s * d[4], 50 + s * d[4])]
    panel(b, dune, [2, 4, 6, 8, 10], near, B, r"\mathrm{B}", r"0.40")
    b.caption = "a dune, $h$ up to 12 m"
