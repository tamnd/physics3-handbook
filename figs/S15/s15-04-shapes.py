"""S15, Chapter 4, fig:cen-shapes (sec:cen-mechanical-energy). Three smooth slides with the same drop of 3.0 m and
the same run of 3.0 m, drawn at one scale: (a) straight, bent into the level run-out over the last 0.3 of the run,
(b) steep at the top, y = h (1 - s)^2, and (c) gentle at the top, y = h (1 - s^2)^2, with s the fraction of the run.
Each ends level on the ground. On the run-out of each an open arrow of the same length, marked 7.67 m/s (SL_V of
_s15_04a.py): the same speed at the bottom.
"""

import numpy as np

from _s15_03a import open_arrow
from _s15_04a import SL_H, SL_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

RUN = 3.0
A_END = 1 / 0.51           # the straight slide bends into its run-out over the last 0.3 of the run


def straight(s):
    return 1 - 0.6 * A_END * s if s <= 0.7 else A_END * (1 - s) ** 2


SHAPES = {
    "straight": straight,
    "steep at the top": lambda s: (1 - s) ** 2,
    "gentle at the top": lambda s: (1 - s * s) ** 2,
}
assert abs(straight(0.7) - (1 - 0.42 * A_END)) < 1e-12 and abs(1 - 0.42 * A_END - 0.09 * A_END) < 1e-12

ALT = ("Three panels, each with a slide from a dashed level line at the top down to hatched ground, and a double "
       "arrow at the left marked 3.0 m from the ground to the top. (a) straight: the slide is a straight slope that "
       "bends into a level run-out. (b) steep at the top: the slide drops steeply at first and levels out slowly. "
       "(c) gentle at the top: the slide starts level, grows steep and levels out again. On the level run-out of "
       "each slide an open arrow of the same length points to the right, marked 7.67 m/s.")


def panel(c, name):
    f = SHAPES[name]
    pts = [(RUN * s, SL_H * f(s)) for s in np.linspace(0, 1, 60)]
    c.path(pts + [(0.0, 0.0)], color=None, closed=True, fill="muted!20", layer=1)
    c.path(pts, color="ink", width=style.CURVE)
    ph.ground(c, -0.9, RUN + 1.6, 0.0)
    c.path([(-0.9, SL_H), (RUN + 1.6, SL_H)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (-0.5, 0.0), (-0.5, SL_H), r"3.0\,\mathrm{m}", offset=0.0)
    p = np.array([RUN + 0.15, 0.14])
    open_arrow(c, p, p + (1.3, 0.0), w=0.07, head=0.28)
    c.label(tuple(p + (0.65, 0.12)), rf"{SL_V:.2f}\,\mathrm{{m/s}}", pos="above", gap=3)


@figure("s15-04-shapes", size=(5.2, 1.7), panels=3, alt=ALT)
def shapes(a, b, c):
    for cv, name in zip((a, b, c), SHAPES, strict=True):
        cv.caption = name
        panel(cv, name)
