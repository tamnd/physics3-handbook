"""F4, Chapter 11, fig:grn-flick. A flick of 2.0 mN s at 30 cm on the cord, by the wave Green's function eq:grn-wave-1d.

From _f4_11: L = 1.20 m, mu = 6.0 g/m, c = sqrt(FT/mu) = 31.62 m/s, the step J/(2 mu c) = 5.27 mm (asserted).
(a) The cord at 3, 6 and 9 ms, one row each (time runs down), the step drawn in the accent between x' - ct and
x' + ct: at 9 ms from 1.5 cm to 58.5 cm, so no edge has reached a post yet (asserted). (b) The plane of x and t: the
wedge |x - x'| < ct shaded up to the posts, its edges in the accent, the three rows of (a) as thin lines, and the
dots where the edges reach the posts, 9.5 ms on the left and 28.5 ms on the right (asserted).
"""

from _f4_11 import CW, FLICK_X, L, STEP

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = (3.0, 6.0, 9.0)
HIT = (1e3 * FLICK_X / CW, 1e3 * (L - FLICK_X) / CW)
TOP = 32.0
H = 0.55  # the height of the step in a row of (a), whose rows are 1 apart
assert round(1e3 * STEP, 2) == 5.27 and [round(t, 1) for t in HIT] == [9.5, 28.5]
assert FLICK_X - CW * ROWS[-1] * 1e-3 > 0 and FLICK_X + CW * ROWS[-1] * 1e-3 < L
assert [round(100 * (FLICK_X + s * CW * 9e-3), 1) for s in (-1, 1)] == [1.5, 58.5]

ALT = ("(a) A cord between two posts 1.2 metres apart, drawn at 3, 6 and 9 milliseconds after a sharp sideways "
       "flick at 30 centimetres: each time a flat step 5.27 millimetres high, centred on the flick, which grows "
       "wider as its two edges run apart. (b) The plane of the place and the time: a shaded wedge opens upward from "
       "the flick; its left edge meets the left post at 9.5 milliseconds and its right edge the right post at 28.5.")


@figure("f4-11-flick", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def flick(a, b):
    f = ph.Frame(a, (0, L), (-0.4, 3.0), box=(0, 0, 2.4, 1.6))
    for i, t in enumerate(ROWS):
        y0 = 2.0 - i
        lo, hi = FLICK_X - CW * t * 1e-3, FLICK_X + CW * t * 1e-3
        a.path([f(0, y0), f(L, y0)], color="muted", width=style.CONSTR, dash="dashed")
        a.path([f(0, y0), f(lo, y0), f(lo, y0 + H), f(hi, y0 + H), f(hi, y0), f(L, y0)], color="accent",
               width=style.CURVE)
        a.label(f(0.92, y0), f"{t:.0f}\\,\\mathrm{{ms}}", pos="above", size="small", gap=3)
    for x, side in ((0, "left"), (L, "right")):
        ph.wall(a, f(x, 0)[0], f(0, -0.2)[1], f(0, 2.9)[1], side=side)
    a.label(f(FLICK_X, 2.0 + H), "5.27\\,\\mathrm{mm}", pos="above", size="small", gap=3)
    a.path([f(FLICK_X, -0.25), f(FLICK_X, 0.0)], color="ink", width=style.VECTOR, arrow="->")
    a.label(f(FLICK_X, -0.25), "x'", pos="below", size="small", gap=1)
    a.caption = "the cord"

    g = ph.Frame(b, (0, L), (0, TOP), box=(0, 0, 2.4, 1.6))
    g.axes("x", "t", "m", "ms", xticks=[0, 0.3, 0.6, 0.9, 1.2], yticks=[0, 10, 20, 30], grid=False)
    b.region([g(FLICK_X, 0), g(0, HIT[0]), g(0, TOP), g(L, TOP), g(L, HIT[1])], color="accent")
    b.path([g(0, HIT[0]), g(FLICK_X, 0), g(L, HIT[1])], color="accent", width=style.CURVE)
    b.path([g(L, 0), g(L, TOP)], color="ink", width=style.CTRL)
    for t in ROWS:
        d = CW * t * 1e-3
        b.path([g(FLICK_X - d, t), g(FLICK_X + d, t)], color="ink", width=style.CONSTR)
    g.point(0, HIT[0], color="accent", r=1.8)
    g.point(L, HIT[1], color="accent", r=1.8)
    b.label(g(0, HIT[0]), "9.5\\,\\mathrm{ms}", pos="above right", size="small", gap=3)
    b.label(g(L, HIT[1]), "28.5\\,\\mathrm{ms}", pos="left", size="small", gap=4)
    b.caption = "the light cone"
