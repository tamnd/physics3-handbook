"""A1, Chapter 4, fig:tel-double-star. The light of the two stars of Alpha Centauri, A (V = -0.01) and B (V = 1.33),
and of the pair together, as fluxes in the units of the flux of a star of V = 0, with the magnitude scale on the
right.

The fluxes add: 1.009 + 0.294 = 1.303, which is V = -0.29 (eq:tel-sum, ex:tel-double-star). The magnitude scale is not
even, since m = -2.5 log10 (F/F_0). The magnitudes are those of data/A1/star-magnitudes.
"""

import math

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

import _a1_04 as t

MA, MB = t.star_named("Rigil Kentaurus")["vmag"], t.star_named("Toliman")["vmag"]
FA, FB = t.flux_ratio(MA), t.flux_ratio(MB)
MAB = t.mag_sum(MA, MB)
assert (MA, MB) == (-0.01, 1.33)
assert round(FA, 3) == 1.009 and round(FB, 3) == 0.294 and round(FA + FB, 3) == 1.303 and round(MAB, 2) == -0.29
assert round(FB / FA, 2) == 0.29

ALT = ("A bar chart of fluxes in the units of the flux of a star of magnitude 0. The bar of star A of Alpha "
       "Centauri, magnitude minus 0.01, is 1.009 high; the bar of star B, magnitude 1.33, is 0.294 high; the bar of "
       "the two together, made of the two stacked, is 1.303 high. A scale of magnitudes on the right, uneven, gives "
       "minus 0.29 for the pair.")

MTICKS = [2.0, 1.0, 0.5, 0.0]


@figure("a1-04-double-star", size=(HALF, 2.4), aspect="auto", alt=ALT)
def double_star(c):
    f = ph.Frame(c, (0, 3.6), (0, 1.5))
    f.axes("", r"F_\mathrm{V}/F_\mathrm{V,0}", "", "", xticks=[], yticks=[0, 0.5, 1.0, 1.5], over=(0.0, 0.1))
    w = 0.7
    for x, h0, h, col, lab in ((0.5, 0, FA, "accent", "A"), (1.5, 0, FB, "accent", "B"),
                               (2.5, 0, FA, "accent", r"A + B"), (2.5, FA, FB, "accent", None)):
        k = 0.55 if h0 == 0 else 0.8
        c.region([f(x - w / 2, h0), f(x + w / 2, h0), f(x + w / 2, h0 + h), f(x - w / 2, h0 + h)], color=col, k=k,
                 edge="ink", width=style.AXIS)
        if lab:
            c.label(f(x, 0), rf"\mathrm{{{lab}}}" if lab != "A + B" else r"\mathrm{A + B}", pos="below", gap=3)
    for x, h in ((0.5, FA), (1.5, FB), (2.5, FA + FB)):
        c.label(f(x, h), f"{h:.3f}", pos="above", gap=2, size="footnotesize")
    # the magnitude scale on the right
    xr = 3.4
    c.path([f(xr, 0.12), f(xr, 1.5)], color="ink", width=style.AXIS)
    for m in MTICKS:
        y = t.flux_ratio(m)
        c.tick(f(xr, y), (1, 0), length=3)
        c.label(f(xr, y), f"{m:g}", pos="right", gap=4, size="footnotesize")
    c.label(f(xr, 1.5), r"m_\mathrm{V}", pos="above", gap=3)
    c.segment(f(2.5 + w / 2, FA + FB), f(xr, FA + FB), color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(xr, FA + FB), color="accent", r=1.8)
    c.label(f(xr, FA + FB), f"{MAB:.2f}", pos="right", gap=4, size="footnotesize", halo=True)
