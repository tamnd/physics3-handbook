"""Q2, Chapter 3, fig:tnl-hard-wall. The wave at a step of 2.0 eV for electrons of 0.2, 1.0 and 1.8 eV, without its
common phase, and the sine of the left side carried on (dashed) to its first zero at x_0 of eq:tnl-hard-wall.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import ONE  # noqa: E402

DATA = []
for e in (0.2, 1.0, 1.8):
    k, q = ONE * math.sqrt(e), ONE * math.sqrt(2 - e)
    DATA.append((e, k, q, math.atan(k / q) / k))
assert [f"{d[3]:.2f} {1 / d[2]:.2f}" for d in DATA] == ["0.14 0.15", "0.15 0.20", "0.18 0.44"]
ALT = ("Three panels, each with a grey ground to the right of x = 0. A wave comes from the left, crosses the edge "
       "of the grey and dies away in it. A dashed curve carries the sine of the left side on to the axis, where a "
       "dot marks its zero, a little inside the grey. In panel a the wave is long and the tail short. In panel c "
       "the wave is short and the tail reaches far beyond the dot.")


@figure("q2-03-hard-wall", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def hard_wall(*panels):
    for c, (e, k, q, x0) in zip(panels, DATA):
        g = ph.Frame(c, (-1.4, 0.8), (-1.25, 1.25), box=(0, 0, 3.8, 2.7))
        c.region([g(0, -1.25), g(0.8, -1.25), g(0.8, 1.25), g(0, 1.25)], color="muted", k=0.8)
        c.arrow(g(-1.4, 0), g(0.8, 0) + (0.15, 0), color="ink", width=style.AXIS)
        c.label(g(0.8, 0) + (0.15, 0), "x", pos="right", gap=3)
        g.curve(lambda x, k=k, x0=x0: math.sin(k * (x0 - x)), 0, x0, n=60, color="ink", dash="dashed",
                width=style.VECTOR)
        g.curve(lambda x, k=k, q=q, x0=x0: math.sin(k * (x0 - x)) if x < 0 else math.sin(k * x0) * math.exp(-q * x),
                n=500, color="accent")
        c.point(g(x0, 0), color="ink", r=2.2)
        c.caption = f"${e}\\,\\mathrm{{eV}}$"
