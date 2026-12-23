"""A1, Chapter 4, fig:tel-exr-balloon. A balloon with an X-ray telescope floats at the height h = 40 km. The air
above it (shaded) is the column that the X-rays cross: straight down from the zenith, or along a slant from a source
30 degrees above the horizon, which crosses a longer path through the same layers (exr:tel-balloon). The layers are
taken as flat. Not to scale.
"""

import math

import _a1_04 as k
from phb.figlib import WIDE, figure, style

H, TOP, W = 1.2, 2.5, 4.0           # the balloon, the top of the drawing, the half width (units of the drawing)
ALT_DEG = 30.0
U = (-math.cos(math.radians(ALT_DEG)), math.sin(math.radians(ALT_DEG)))   # toward the low source, up and left
assert round(1 / math.sin(math.radians(ALT_DEG)), 6) == 2.0

ALT = ("A side view, not to scale. A flat ground at the bottom, and a balloon with a telescope hanging under it at "
       "the height h = 40 km. The air above the balloon is shaded up to the top of the drawing. One arrow comes "
       "straight down from the zenith to the balloon. A second arrow comes from a source 30 degrees above the "
       "horizon, along a slant through the shaded air, and its path through the shaded layer is longer than that "
       "of the first arrow. The angle of 30 degrees is marked between the slanted arrow and the horizontal.")


@figure("a1-04-exr-balloon", size=(WIDE, 2.2), alt=ALT)
def exr_balloon(c):
    c.path([(-W, 0), (W, 0)], color="ink", width=style.VECTOR)
    for x in [-W + 0.3 * i for i in range(int(2 * W / 0.3) + 1)]:
        c.path([(x, 0), (x - 0.15, -0.15)], color="muted", width=style.CONSTR)
    c.region([(-W, H + 0.25), (W, H + 0.25), (W, TOP), (-W, TOP)], color="muted", k=0.8)
    c.text((W, TOP), "air above the balloon", pos="below left", gap=3)
    # the balloon, its line and the telescope
    c.circle((0.0, H + 0.12), 0.13, color="ink", width=style.VECTOR, fill="white")
    c.path([(0.0, H - 0.01), (0.0, H - 0.25)], color="ink", width=style.CONSTR)
    c.path([(-0.1, H - 0.25), (0.1, H - 0.25), (0.1, H - 0.38), (-0.1, H - 0.38)], color="ink",
           width=style.VECTOR, closed=True, fill="white")
    c.path([(0.6, 0), (0.6, H - 0.3)], color="muted", width=style.CONSTR, arrow="<->")
    c.label((0.6, (H - 0.3) / 2), rf"h = {k.BALLOON:g}\,\mathrm{{km}}", pos="right", gap=2)
    # the two paths of the X-rays
    c.arrow((0.0, TOP + 0.2), (0.0, H + 0.3), color="accent", width=style.VECTOR)
    c.text((0.0, TOP + 0.2), "from the zenith", pos="right", gap=3)
    L = (TOP + 0.2 - H - 0.3) / U[1]
    p0 = (U[0] * L, H + 0.3 + U[1] * L)
    c.arrow(p0, (0.0, H + 0.3), color="accent", width=style.VECTOR, dash="dashed")
    c.text(p0, "from a source low in the sky", pos="above", gap=2)
    c.path([(-1.2, H + 0.3), (0.0, H + 0.3)], color="muted", width=style.CONSTR, dash="dotted")
    c.angle((0.0, H + 0.3), (U[0], H + 0.3 + U[1]), (-1.0, H + 0.3), label=r"30^\circ", r=26.0)
    c.text((W, 0.15), "not to scale", pos="above left", gap=2, color="mutedtext")
