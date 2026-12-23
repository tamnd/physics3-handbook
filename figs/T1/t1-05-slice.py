"""T1, Chapter 5, fig:htr-slice. Thin slices of a wall where the curve of the temperature bends upward and downward.

(a) T = 1.9 exp(-1.25 x) and (b) T = 1.75 - 0.32 exp(0.95 x) + 0.32, in the units of the panel. The arrows of the flux
density at the two faces are as long as the slopes there, so that in (a) more heat enters than leaves, and in (b) less.
"""

import math

from _t1_05 import rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def up(x: float) -> float:
    return 1.9 * math.exp(-1.25 * x)


def down(x: float) -> float:
    return 2.07 - 0.32 * math.exp(0.95 * x)


def slope(g, x: float) -> float:
    return (g(x - 1e-4) - g(x + 1e-4)) / 2e-4


assert slope(up, 0.65) > 1.5 * slope(up, 1.05) and slope(down, 1.05) > 1.4 * slope(down, 0.65)
ALT = ("Two graphs of the temperature against the position in a wall, each falling to the right, with a thin "
       "slice marked in the middle. (a) The curve is steep on the left and flattens out. The arrow of heat into "
       "the left face of the slice is longer than the arrow out of the right face, and the slice is labelled "
       "warms. (b) The curve is flat on the left and gets steeper. The arrow into the slice is shorter than the "
       "arrow out of it, and the slice is labelled cools.")


def panel(c, g, word):
    f = ph.Frame(c, (0, 1.9), (0, 2.0), box=(0, 0, 2.0, 1.75))
    x0, x1 = 0.65, 1.05
    rect(c, *f(x0, 0), *f(x1, 2.0), fill=tint("muted", 0.75), color="muted", width=style.CONSTR)
    f.axes("x", "T", "", "", xticks=[], yticks=[], over=0.15)
    f.curve(g, 0, 1.8, color="series1")
    y = 0.28
    s0, s1 = 0.42 * slope(g, x0), 0.42 * slope(g, x1)
    c.arrow(f(x0 - s0 - 0.03, y), f(x0 - 0.03, y), color="series2", width=1.6)
    c.arrow(f(x1 + 0.03, y), f(x1 + s1 + 0.03, y), color="series2", width=1.6)
    c.text(f((x0 + x1) / 2, 2.0), word, pos="above", gap=3)
    c.brace(f(x1, -0.03), f(x0, -0.03), r"\Delta x")


@figure("t1-05-slice", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def slices(a, b):
    panel(a, up, "warms")
    a.caption = "the curve bends upward"
    panel(b, down, "cools")
    b.caption = "the curve bends downward"
