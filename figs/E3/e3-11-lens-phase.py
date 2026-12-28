"""E3, Chapter 11, fig:fop-lens-phase. Why a thin lens adds the phase -k rho^2/(2f).

(a) A thin biconvex lens (lens of _e3_03) on its axis (dashed), thicker on the axis than at the edge. A plane wave
comes in from the left, drawn as four upright wavefronts 0.4 units apart and two rays at +-0.6; behind the lens
the wavefronts are arcs of circles about the focus F, a distance f = 3.0 units behind the lens, 0.4 units apart and
cut to the cone from the rim of the lens (+-1.0) to F (thin grey lines), and the two rays run to F. The distance f
is marked below.

(b) For f = 200 mm, against the distance rho from the axis from -12 to 12 mm, two optical paths in mm, each counted
from its value on the axis: through the glass, -rho^2/(2f); from the lens to the focus, sqrt(f^2 + rho^2) - f,
which is +rho^2/(2f) to 3.3e-4 mm here, a thousandth of the 0.36 mm at the edge (asserted; the curve drawn
is rho^2/(2f)); and their sum, 0 for every rho (dashed). At rho = 10 mm each has changed by
0.01^2 / (2 x 0.2) m = 2.5e-4 m = 0.25 mm (asserted), marked with dots.
"""

import math

import numpy as np

from _e3_03 import axis, lens
from _e3_07 import ray
from _e3_11 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 200.0
RM = 12.0
assert abs(0.01 ** 2 / (2 * 0.2) - 2.5e-4) < 1e-15
assert abs(10.0 ** 2 / (2 * F) - 0.25) < 1e-12
_r = np.linspace(-RM, RM, 241)
assert np.max(np.abs(np.sqrt(F * F + _r ** 2) - F - _r ** 2 / (2 * F))) < 3.3e-4

FD, LH = 3.0, 1.0             # (a): the drawn focal length and half height of the lens

ALT = ("Two panels. (a) A thin lens, thicker in the middle than at the edge, on a dashed axis. Plane wavefronts, "
       "upright lines, come in from the left; behind the lens the wavefronts are arcs that close in on the focus F, "
       "a distance f behind the lens. (b) A graph against the distance rho from the axis, from minus 12 to 12 mm, "
       "for a lens with f = 200 mm: the change of the path through the glass is a downward parabola, the change of "
       "the path from the lens to the focus an upward parabola of the same size, and their sum is a flat dashed line "
       "at 0. At rho = 10 mm the two parabolas are at plus and minus 0.25 mm, marked with dots.")


@figure("e3-11-lens-phase", size=(W(1.0), 2.05), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def lens_phase(a, b):
    # (a) the lens and the two waves
    axis(a, -2.4, FD + 0.4)
    for x in (-2.0, -1.6, -1.2, -0.8):
        a.segment((x, -0.85), (x, 0.85), color="accent", width=style.VECTOR)
    al = math.degrees(math.atan2(LH, FD))
    for x in (0.4, 0.8, 1.2, 1.6, 2.0, 2.4):
        r = FD - x
        a.arc((FD, 0.0), r, 180 - al, 180 + al, color="accent", width=style.VECTOR)
    for s in (1, -1):
        a.segment((0.0, s * LH), (FD, 0.0), color="muted", width=style.CONSTR)
        ray(a, (-2.4, s * 0.6), (0.0, s * 0.6), color="ink", width=style.CTRL, at=0.3)
        ray(a, (0.0, s * 0.6), (FD, 0.0), color="ink", width=style.CTRL, at=0.85)
    lens(a, 0.0, LH)
    a.point((FD, 0.0), r"F", pos="above right")
    ph.dimension(a, (FD, -1.3), (0.0, -1.3), "f", ext=False, color="ink")
    a.caption = "the waves"
    # (b) the two paths
    f = ph.Frame(b, (-RM, RM), (-0.4, 0.4), box=(0.0, 0.0, 3.6, 2.2))
    f.axes(r"\rho", r"\text{change of path}", "mm", "mm", xticks=[-12, -6, 0, 6, 12],
           yticks=[-0.4, -0.2, 0, 0.2, 0.4], grid=False, over=0.15, xat=-0.4)
    rs = np.linspace(-RM, RM, 241)
    f.curve((rs, rs ** 2 / (2 * F)), color="accent", width=style.CURVE)
    f.curve((rs, -rs ** 2 / (2 * F)), color="ink", width=style.CURVE)
    f.curve((rs, 0 * rs), color="accent", width=style.VECTOR, dash="dashed")
    b.text(f(-5.0, 0.31), "lens to focus", pos="center", gap=0)
    b.text(f(-4.5, -0.32), "through the glass", pos="center", gap=0)
    b.text(f(-8.0, 0.0), "sum", pos="above", gap=2)
    for s in (1, -1):
        b.point(f(10.0, s * 0.25), color="ink", r=1.9)
    b.label(f(10.0, 0.25), r"0.25\ \mathrm{mm}", pos="left", gap=3)
    b.label(f(10.0, -0.25), r"-0.25\ \mathrm{mm}", pos="left", gap=3)
    b.caption = "the paths, f = 200 mm"
