"""M2, Chapter 8, fig:stw-end-correction. A tube of radius r and length L = 6r, closed at the bottom, to scale (r = 0.5
units of the drawing). The largest displacement of the air in the fundamental, s = sin(pi y/(2 L_eff)) with
L_eff = L + 0.6r, drawn beside the tube (ink, dashed above the open end); the antinode (filled) at y = L_eff, 0.6r
above the open end."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

R = 0.5
L = 6 * R
LE = L + 0.6 * R

ALT = ("A narrow tube drawn upright, closed at the bottom and open at the top, six times as long as its radius. "
       "Beside it a curve gives the largest displacement of the air: zero at the closed bottom, growing upward, and "
       "largest a little above the open top, where a filled circle marks the antinode. The gap between the open end "
       "and the antinode is marked 0.6 r, and the whole height from the bottom to the antinode is a quarter "
       "wavelength.")


@figure("m2-08-end-correction", size=(WIDE, 3.4), alt=ALT)
def end_correction(c):
    c.path([(-R, L), (-R, 0), (R, 0), (R, L)], color="ink", width=style.CURVE)
    c.path([(-R - 0.08, -0.04), (R + 0.08, -0.04)], color="ink", width=style.CURVE * 2)
    x0, amp = 1.3, 1.4
    ys = np.linspace(0, LE, 201)
    inside = ys <= L
    c.path([(x0, 0), (x0, LE + 0.3)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.path([(x0 + amp * np.sin(np.pi * y / (2 * LE)), y) for y in ys[inside]], color="ink", width=style.CURVE)
    c.path([(x0 + amp * np.sin(np.pi * y / (2 * LE)), y) for y in ys[~inside]], color="ink", width=style.CURVE,
           dash="dashed")
    c.point((x0, 0), hollow=True, r=2.2)
    c.point((x0 + amp, LE), r=2.2)
    c.label((x0 + amp * np.sin(0.2 * np.pi), 0.4 * LE), "s", pos="right", gap=6)
    for y in (L, LE):
        c.path([(-R - 0.2, y), (x0 + amp + 0.2, y)], color="mutedtext", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (-R - 0.45, 0), (-R - 0.45, L), label="L")
    ph.dimension(c, (x0 + amp + 0.55, L), (x0 + amp + 0.55, LE), label="0.6r")
    ph.dimension(c, (x0 + amp + 1.05, 0), (x0 + amp + 1.05, LE), label="\\lambda/4")
    ph.dimension(c, (0, L + 0.45), (R, L + 0.45), label="r")
    assert abs((LE - L) / R - 0.6) < 1e-12
