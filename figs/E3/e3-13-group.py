"""E3, Chapter 13, fig:lim-group. The index and the group index of fused silica, from the Sellmeier fit of Malitson.

Against lambda from 0.4 to 2.0 um: n (solid, the accent) and n_g = n - lambda dn/dlambda (dashed, ink), from
n_silica and ng_silica of _e3_13c. Asserted there: n_g - n is 0.044 at 400 nm and 0.019 at 1550 nm; the least n_g
is 1.4616 at 1.273 um. That point is marked with a dot and a dotted line down to the axis, labelled with its value;
a second dotted line marks 1550 nm. The y axis runs from 1.43 to 1.52.
"""

import numpy as np

from _e3_13 import W
from _e3_13c import LAM_NG_MIN, NG_MIN, n_silica, ng_silica
from phb.figlib import figure, style
from phb.figlib import physics as ph

LS = np.linspace(0.4, 2.0, 801)
NS, GS = n_silica(LS), ng_silica(LS)
Y0, Y1 = 1.43, 1.52
assert Y0 < float(NS.min()) and float(GS.max()) < Y1
assert round(float(GS[0]), 3) == 1.514 and round(float(NS[0]), 3) == 1.470
BOX = (0.0, 0.0, 4.2, 2.0)

ALT = ("A graph against the wavelength from 0.4 to 2 micrometres of the index of fused silica, solid, and of its "
       "group index, dashed. The index falls smoothly from 1.470 to 1.438. The group index lies above it "
       "everywhere: it starts at 1.514 at 0.4 micrometres, falls to a lowest value of 1.4616 at 1.273 micrometres, "
       "which is marked, and then rises slowly again. A dotted line marks 1.55 micrometres, where the group index "
       "is 0.019 above the index.")


@figure("e3-13-group", size=(W(0.85), 2.4), alt=ALT)
def group(c):
    f = ph.Frame(c, (0.4, 2.0), (Y0, Y1), box=BOX)
    f.axes(r"\lambda\;(\mu\mathrm{m})", "", xticks=[0.4, 0.8, 1.2, 1.6, 2.0], yticks=[1.44, 1.46, 1.48, 1.50, 1.52],
           grid=False, over=(0.15, 0.1))
    for x in (LAM_NG_MIN, 1.55):
        c.segment(f(x, Y0), f(x, float(ng_silica(x))), color="muted", width=style.CONSTR, dash="dotted")
    f.curve((LS, GS), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((LS, NS), color="accent", width=style.CURVE)
    f.point(LAM_NG_MIN, NG_MIN)
    c.label(f(LAM_NG_MIN, NG_MIN), r"1.4616", pos="above", gap=3)
    c.label(f(0.62, float(ng_silica(0.62))), r"n_\mathrm{g}", pos="above right", gap=2)
    c.label(f(0.62, float(n_silica(0.62))), "n", pos="below left", gap=2)
