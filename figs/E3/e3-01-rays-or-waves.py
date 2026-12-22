"""E3, Chapter 1, fig:lit-rays-or-waves. The light of a 650 nm beam 2.0 m behind slits of three widths.

The irradiance across the wall (_e3_01.slit, the Fresnel integral over the slit), each curve scaled to its own highest
point, with the geometric shadow of the slit dashed. (a) a = 5 mm, N_F = a^2/(lam L) = 19: the ray picture, with small
fringes at the edges. (b) a = 0.5 mm, N_F = 0.19: the spot is wider than the slit. (c) a = 0.05 mm, N_F = 0.0019: a
band whose centre is 2 lam L/a = 52 mm wide, a thousand times the slit (asserted). Note the scale of (c).
"""

import numpy as np

from _e3_01 import slit
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LAM, L = 650e-9, 2.0
CASES = [(5e-3, 8.0, "a slit of 5 mm"), (0.5e-3, 8.0, "a slit of 0.5 mm"), (0.05e-3, 80.0, "a slit of 0.05 mm")]
NF = [round(a * a / (LAM * L), 4) for a, _, _ in CASES]
assert NF == [19.2308, 0.1923, 0.0019]
assert round(2 * LAM * L / 0.05e-3 * 1e3) == 52

ALT = ("Three graphs of the light across a wall 2 metres behind a slit, each against the position in millimetres, "
       "with the edges of the slit's geometric shadow dashed. (a) A slit of 5 millimetres: a flat top as wide as the "
       "slit with small ripples at its edges. (b) A slit of 0.5 millimetres: a smooth hump several millimetres wide, "
       "much wider than the slit. (c) A slit of 0.05 millimetres, on a scale ten times wider: a central band about 52 "
       "millimetres wide with weak side bands.")


@figure("e3-01-rays-or-waves", size=(FULL - 0.1, 1.9), panels=3, share=False, alt=ALT)
def rays_or_waves(*panels):
    for p, (a, half, lab) in zip(panels, CASES):
        f = ph.Frame(p, (-half, half), (0.0, 1.15), box=(0.0, 0.0, 4.0, 2.6))
        f.axes("x", r"I" if p is panels[0] else "", "mm", "", xticks=[-half, -half / 2, 0, half / 2, half],
               yticks=[0, 1] if p is panels[0] else [], xat=0.0, yat=-half, grid=False)
        xs = np.linspace(-half, half, 801) * 1e-3
        irr = slit(xs, a)
        f.curve((xs * 1e3, irr / irr.max()))
        for s in (-1, 1):
            f.curve(([s * a / 2 * 1e3] * 2, [0.0, 1.1]), color="muted", width=style.CONSTR, dash="dashed")
        p.caption = lab
