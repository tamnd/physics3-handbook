"""S15, Chapter 13, fig:flu-opening (the opening and the Predict). (a) A garden hose held level above the ground. Two
jets leave its end: a wide jet from the open end that lands close, and a thin jet from the end with a thumb over
part of it that lands far away. The jets are drawn as level launches from the same height, x = v sqrt(2 (H - y)/g),
with a speed four times as large for the thin jet (in the drawing only). (b) A stream of water from a tap that
narrows as it falls: its width goes as 1/sqrt(v), with v^2 = v0^2 + 2 g d after a drop d (in the drawing only, the
flow the same at each height).
"""

import math

import numpy as np

from phb.figlib import figure, style

H = 1.15                      # the height of the hose above the ground
X_END = 0.55                  # the end of the hose
V_OPEN, V_THUMB = 0.9, 3.6    # the two speeds, in the units of the drawing (g = 9.81)
GD = 9.81

ALT = ("Two panels. (a) A hose comes in level from the left, above the ground. A wide jet of water falls from "
       "its end and lands close to it, labelled open end. A thin jet from the same end arcs far to the right before "
       "it lands, labelled thumb over the end. (b) A tap seen from the side, with a stream of water "
       "that falls from it. The stream is wide just under the tap and grows narrow as it falls, labelled wide "
       "and slow near the top and narrow and fast near the bottom.")


def jet(v, n=60):
    """The path of a level jet from the end of the hose, down to the ground."""
    t = np.linspace(0.0, math.sqrt(2 * H / GD), n)
    return [(X_END + v * s, H - 0.5 * GD * s * s) for s in t]


def hose(a):
    a.segment((-0.45, 0.0), (2.55, 0.0), color="ink", width=style.VECTOR)
    a.segment((-0.45, H), (X_END, H), color="ink", width=3.6)
    a.segment((-0.45, H), (X_END - 0.01, H), color="white", width=1.8)
    wide = jet(V_OPEN)
    thin = jet(V_THUMB)
    a.path(wide, color="series1", width=3.0)
    a.path(thin, color="series1", width=0.9)
    a.text((X_END + 0.12, 0.45), "open end", pos="left")
    a.text((X_END + 0.05, H + 0.06), "thumb over the end", pos="above right")


def tap(b):
    # the tap: a level spout from a wall on the left, turned down at its end
    b.path([(-0.9, 1.55), (-0.15, 1.55), (-0.15, 1.42)], color="ink", width=4.0)
    b.segment((-0.9, 1.3), (-0.9, 1.8), color="ink", width=style.VECTOR)
    top, bottom = 1.38, 0.0
    v0, half0 = 0.5, 0.13
    ys = np.linspace(top, bottom, 50)
    halves = [half0 * math.sqrt(v0 / math.sqrt(v0 ** 2 + 2 * GD * (top - y))) for y in ys]
    left = [(-0.15 - w, y) for w, y in zip(halves, ys)]
    right = [(-0.15 + w, y) for w, y in zip(halves, ys)]
    b.region(left + right[::-1], color="series1", k=0.55, edge="series1", width=style.CTRL)
    b.text((-0.15 + half0 + 0.04, 1.18), "wide and slow", pos="right")
    b.text((-0.15 + halves[-1] + 0.06, 0.15), "narrow and fast", pos="right")


@figure("s15-13-opening", size=(4.75, 1.95), panels=2, ratios=(1.25, 1.0), alt=ALT)
def opening(a, b):
    a.caption = "a garden hose"
    b.caption = "a tap"
    hose(a)
    tap(b)
