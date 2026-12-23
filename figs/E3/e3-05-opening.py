"""E3, Chapter 5, fig:pol-opening. A stylized lake in the afternoon sun, seen through a sheet of polarizer: the sheet is
the frame round each panel, with short lines on it along its axis. The sky, the sun, the far shore and the trees are
drawn by one function and are the same in both panels. Light reflected from the water near Brewster's angle is
mostly polarized horizontally (sec:pol-reflection), so:
(a) with the axis of the sheet horizontal the glare passes, and bright white streaks cover the water;
(b) with the axis vertical the glare is much weaker (a few faint streaks), and the stones on the bottom show.
Not to scale.
"""

import numpy as np

from _e3_05 import W
from phb.figlib import FILL, figure, style

X1, Y1 = 4.0, 3.0                  # the scene
SHORE, BAND = 1.7, 0.32           # the height of the water line, the width of the frame
RNG = np.random.default_rng(5)
STREAKS = [(RNG.uniform(0.15, 3.85), RNG.uniform(0.12, SHORE - 0.1), RNG.uniform(0.25, 0.9)) for _ in range(46)]
STONES = [(0.55, 0.32, 0.36), (1.45, 0.2, 0.3), (2.6, 0.38, 0.4), (3.45, 0.22, 0.28), (1.0, 0.75, 0.24),
          (2.05, 0.66, 0.22), (3.1, 0.84, 0.2), (0.35, 1.05, 0.16), (1.7, 1.1, 0.15), (2.75, 1.22, 0.13)]
assert all(y + 0.5 * w * 0.45 < SHORE for _, y, w in STONES)

ALT = ("Two panels of the same lake in the afternoon sun, each seen through a sheet of polarizer drawn as a frame "
       "with short lines that show its axis. In both the sky, the sun, the far shore and the trees look the same. (a) "
       "The axis of the sheet is horizontal: bright white streaks of glare cover the water. (b) The axis is "
       "vertical: only a few faint streaks are left, and stones on the bottom of the lake show through the water.")


def _ellipse(c, x, y, w, h, **kw):
    t = np.linspace(0, 2 * np.pi, 49)
    c.path(np.stack([x + 0.5 * w * np.cos(t), y + 0.5 * h * np.sin(t)], axis=1), closed=True, **kw)


def _scene(c):
    # the sky and the sun
    c.polygon([(0, SHORE), (X1, SHORE), (X1, Y1), (0, Y1)], color=None, fill="muted!8", layer=FILL)
    c.circle((3.05, 2.55), 0.2, color="muted", width=style.CTRL, fill="white")
    # the far shore: low hills, and trees on them
    xs = np.linspace(0, X1, 81)
    hill = SHORE + 0.18 + 0.09 * np.sin(2.1 * xs + 0.4) + 0.05 * np.sin(5.3 * xs)
    c.polygon(np.concatenate([np.stack([xs, hill], 1), [(X1, SHORE), (0, SHORE)]]), color=None, fill="muted!40")
    for x, h in ((0.25, 0.55), (0.5, 0.42), (0.8, 0.62), (1.15, 0.38), (1.9, 0.5), (2.2, 0.66), (2.5, 0.44),
                 (3.55, 0.58), (3.8, 0.4)):
        base = SHORE + 0.18 + 0.09 * np.sin(2.1 * x + 0.4) + 0.05 * np.sin(5.3 * x) - 0.04
        c.polygon([(x - 0.13, base), (x + 0.13, base), (x, base + h)], color=None, fill="muted!75")
    # the water
    c.polygon([(0, 0), (X1, 0), (X1, SHORE), (0, SHORE)], color=None, fill="accent!16")
    c.segment((0, SHORE), (X1, SHORE), color="muted", width=style.CONSTR)


def _frame(c, axis):
    """The sheet: a band round the scene, with short lines along its axis in the top and bottom parts of the band."""
    x0, y0, x1, y1 = -BAND, -BAND, X1 + BAND, Y1 + BAND
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, fill="muted!30",
              layer=FILL - 1)
    c.polygon([(0, 0), (X1, 0), (X1, Y1), (0, Y1)], color="ink", width=style.CTRL)
    for yc in (-0.5 * BAND, Y1 + 0.5 * BAND):
        for xc in (0.7, 2.0, 3.3):
            if axis == "horizontal":
                c.segment((xc - 0.3, yc), (xc + 0.3, yc), color="ink", width=style.CTRL)
            else:
                for dx in (-0.12, 0.0, 0.12):
                    c.segment((xc + dx, yc - 0.1), (xc + dx, yc + 0.1), color="ink", width=style.CTRL)


@figure("e3-05-opening", size=(W(1.0), 2.3), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-BAND - 0.02, X1 + BAND + 0.02, -BAND - 0.02, Y1 + BAND + 0.02)
    # (a) the glare passes
    _scene(a)
    _frame(a, "horizontal")
    a.polygon([(0.05, 0.05), (X1 - 0.05, 0.05), (X1 - 0.05, SHORE - 0.05), (0.05, SHORE - 0.05)], color=None,
              fill="white", opacity=0.55)
    for x, y, w in STREAKS:
        a.segment((max(x - 0.5 * w, 0.06), y), (min(x + 0.5 * w, X1 - 0.06), y), color="white", width=2.6)
    a.caption = "the axis horizontal"
    # (b) the glare is weak and the bottom shows
    _scene(b)
    _frame(b, "vertical")
    for x, y, w in STREAKS[:6]:                       # the faint streaks first: the stones lie over them
        b.segment((x - 0.25 * w, y), (x + 0.25 * w, y), color="white", width=1.2, opacity=0.7)
    for x, y, w in STONES:
        _ellipse(b, x, y, w, 0.45 * w, color="muted", width=style.CONSTR, fill="muted!45")
    b.caption = "the axis vertical"
