"""F4, Chapter 6, fig:pde-pipe. A pulse of sound in a pipe open at both ends.

Air at 20 C, c = 343.25 m/s; the pipe is L = 0.50 m long. (a) The pipe from the side, open at x = 0 and x = L, with a
pulse of high pressure (accent tint) centred at x = 0.20 m and an arrow c to the right; the length L marked below.
(b) The path of the pulse in the plane of x (m) and t (ms): from x = 0.20 m to the right end at 0.874 ms (solid, high
pressure), back to the left end at 2.331 ms (dashed, low pressure: an open end turns the sign), and on to x = 0.20 m
at 2L/c = 2.913 ms (solid again), all asserted. The level 2L/c dotted.
"""

import numpy as np
from _f4_06 import C_AIR

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, X0 = 0.50, 0.20
T1 = (L - X0) / C_AIR * 1e3
T2 = T1 + L / C_AIR * 1e3
T3 = T2 + X0 / C_AIR * 1e3
assert round(T1, 3) == 0.874 and round(T2, 3) == 2.331 and round(T3, 3) == 2.913
assert abs(T3 - 2 * L / C_AIR * 1e3) < 1e-12

ALT = ("(a) A pipe drawn from the side, open at both ends, 0.50 m long. A shaded slice inside it, a little left of the "
       "middle, is the pulse of high pressure, with an arrow to the right labelled c. (b) Position along the pipe "
       "across, time upwards in milliseconds. The path of the pulse runs as a solid line to the right end, turns and "
       "runs back as a dashed line to the left end, turns again and runs as a solid line to its starting place at "
       "2.91 ms.")


@figure("f4-06-pipe", size=(FULL, 2.0), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def pipe(a, b):
    a.view(-0.06, 0.58, -0.19, 0.2)
    h = 0.07
    for y in (-h, h):
        a.path([(0.0, y), (L, y)], color="ink", width=style.VECTOR)
    for k, w in ((0.82, 0.06), (0.55, 0.03)):
        a.region([(X0 - w, -h), (X0 + w, -h), (X0 + w, h), (X0 - w, h)], color="accent", k=k)
    a.arrow((X0 + 0.07, 0.0), (X0 + 0.17, 0.0), color="ink", width=style.VECTOR)
    a.label((X0 + 0.17, 0.0), "c", pos="right", size="small", gap=2)
    a.text((X0, h), "high pressure", pos="above", size="small", gap=3)
    a.text((0.0, -h), "open", pos="below", size="small", gap=3)
    a.text((L, -h), "open", pos="below", size="small", gap=3)
    a.arrow((0.15, -0.15), (0.0, -0.15), color="ink", width=style.CTRL)
    a.arrow((0.35, -0.15), (L, -0.15), color="ink", width=style.CTRL)
    a.label((L / 2, -0.15), "L = 0.50\\,\\mathrm{m}", pos="center", size="small")
    a.caption = "the pipe"

    f = ph.Frame(b, (0, L), (0, 3.2), box=(0, 0, 1.6, 1.45))
    f.axes("x", "t", "m", "ms", xticks=[0, 0.25, 0.5], yticks=[0, 1, 2, 3], grid=False)
    f.curve((np.array([X0, L]), np.array([0.0, T1])), color="accent", width=style.CURVE)
    f.curve((np.array([L, 0.0]), np.array([T1, T2])), color="accent", width=style.CURVE, dash="dashed")
    f.curve((np.array([0.0, X0]), np.array([T2, T3])), color="accent", width=style.CURVE)
    b.path([f(0, T3), f(L, T3)], color="ink", width=style.CTRL, dash="dotted")
    b.label(f(L, T3), "2L/c", pos="right", size="small", gap=3)
    f.point(X0, 0.0, r=2.0, color="accent")
    f.point(X0, T3, r=2.0, color="accent")
    b.text(f(0.39, 0.45), "high", pos="right", size="small", gap=3)
    b.text(f(0.25, 1.6), "low", pos="above right", size="small", gap=3)
    b.caption = "the path of the pulse"
