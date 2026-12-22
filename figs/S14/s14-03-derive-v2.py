"""S14, Chapter 3, fig:acc-derive-v2. The two steps of the derivation of v^2 = v0^2 + 2 a Δx (der:acc-constant-
equations), as pictures of the trapezoid under a straight velocity-time line, with no numbers.

(a) The area: the trapezoid has the same area as the rectangle whose height is the mean of v0 and v (dashed line),
so Δx = (v0 + v) t / 2. (b) The width: the slope of the top side is a, so the rise v - v0 is a t and t = (v - v0)/a.
The shape is drawn with v0 = 4, v = 16, t = 6 (the trapezoid of fig:acc-trapezoid), but no values are shown.
"""

from _s14_03a import TRAP_T, TRAP_V, TRAP_V0

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MEAN = (TRAP_V0 + TRAP_V) / 2

ALT = ("Two copies of a shaded trapezoid under a straight line that rises on a velocity-time graph with no numbers. "
       "Left: the left side has the height v0, the right side the height v and the bottom the width t; a dashed "
       "horizontal line at the height (v0 + v)/2 crosses the slanted top at its middle, and the area is written "
       "Δx = (v0 + v) t / 2. Right: a right triangle on top of the trapezoid has the width t and the height "
       "v - v0 = a t, and the slanted side is marked slope a.")


@figure("s14-03-derive-v2", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def derive(ca, cb):
    for c in (ca, cb):
        f = ph.Frame(c, (0, 7), (0, 19), box=(0.0, 0.0, 2.0, 1.6))
        f.axes("t", "v", "", "", xticks=[], yticks=[], grid=False)
        c.region([f(0, 0), f(TRAP_T, 0), f(TRAP_T, TRAP_V), f(0, TRAP_V0)], k=0.75)
        c.path([f(0, TRAP_V0), f(TRAP_T, TRAP_V)], color="accent", width=style.CURVE)
        c.helper(f(TRAP_T, 0), f(TRAP_T, TRAP_V))
        c.label(f(0, TRAP_V0), "v_0", pos="left", gap=3)
        c.label(f(TRAP_T, 0), "t", pos="below", gap=3)
        if c is ca:
            c.path([f(0, MEAN), f(TRAP_T, MEAN)], color="ink", width=style.CTRL, dash="dashed")
            c.label(f(TRAP_T, TRAP_V), "v", pos="right", gap=3)
            c.label(f(TRAP_T, MEAN), r"\frac{v_0 + v}{2}", pos="right", gap=3)
            c.label(f(TRAP_T / 2, MEAN / 2.4), r"\Delta x = \frac{(v_0 + v)\,t}{2}", pos="center")
        else:
            c.path([f(0, TRAP_V0), f(TRAP_T, TRAP_V0)], color="ink", width=style.CTRL)
            c.label(f(TRAP_T, (TRAP_V0 + TRAP_V) / 2), r"v - v_0 = at", pos="right", gap=3)
            c.label(f(TRAP_T / 2, TRAP_V0), r"t", pos="below", gap=2)
            c.label(f(TRAP_T * 0.42, TRAP_V0 + (TRAP_V - TRAP_V0) * 0.42), r"\text{slope } a", pos="above left",
                    gap=3)
