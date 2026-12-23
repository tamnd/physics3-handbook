"""F4, Chapter 6, fig:pde-opening. A drop of food colouring spreads in set gelatine.

A dye with D = 4.0e-10 m^2/s from a drop of the width sigma0 = 1.0 mm (see _f4_06). (a) to (c) The drop in a glass
70 mm wide after 1 h, 1 day and 3 days at one scale: grey disks at 0.5, 1, 1.5 and 2 widths, darker inside, each
drop against its own centre, and a circle at the width sigma (accent). The widths are 1.97, 8.37 and 14.43 mm.
(d) sigma^2 against t in days: the line sigma0^2 + 2 D t with the slope 2D = 69.12 mm^2/day (asserted) and the three
times as dots at 3.88, 70.12 and 208.36 mm^2.
"""

import numpy as np
from _f4_06 import D_DYE, S0_DYE, S_DYE, T_DYE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SLOPE = 2 * D_DYE * 86400 * 1e6
assert round(SLOPE, 2) == 69.12
DAYS = [t / 86400 for t in T_DYE]
S2 = [s * s * 1e6 for s in S_DYE]
RINGS = [(2.0, 0.9), (1.5, 0.8), (1.0, 0.68), (0.5, 0.52)]

ALT = ("Three tall glasses drawn side by side, each 70 millimetres wide, with a grey blot of dye at mid height, darkest "
       "at its centre. A coloured circle at the width of each blot is 4 millimetres across after 1 hour, 17 after 1 day "
       "and 29 after 3 days. Beside them a graph of the width squared in square millimetres "
       "against the time in days, from 0 to 3: three dots lie on a straight line that rises from about 1 to about 208.")


def glass(c, s_mm, cap):
    c.view(-38, 38, -48, 48)
    c.path([(-35, 46), (-35, -46), (35, -46), (35, 46)], color="ink", width=style.VECTOR)
    for k, kt in RINGS:
        th = np.linspace(0, 2 * np.pi, 145)
        r = k * s_mm
        c.region(np.stack([r * np.cos(th), r * np.sin(th)], 1), color="muted", k=kt)
    c.circle((0, 0), s_mm, color="accent", width=style.CTRL)
    c.caption = cap


@figure("f4-06-opening", size=(FULL, 2.3), panels=4, ratios=(0.62, 0.62, 0.62, 2.1), share=False, alt=ALT)
def opening(a, b, c, d):
    glass(a, S_DYE[0] * 1e3, "after 1 h")
    glass(b, S_DYE[1] * 1e3, "after 1 day")
    glass(c, S_DYE[2] * 1e3, "after 3 days")

    f = ph.Frame(d, (0, 3.3), (0, 240), box=(0, 0, 3.0, 1.75))
    f.axes("t", "\\sigma^2", "day", "mm^2", xticks=[0, 1, 2, 3], yticks=[0, 100, 200], grid=False)
    tt = np.linspace(0, 3.2, 161)
    f.curve((tt, S0_DYE ** 2 * 1e6 + SLOPE * tt), color="accent", width=style.CURVE)
    for t, s2 in zip(DAYS, S2):
        f.point(t, s2, r=2.0)
    d.label(f(DAYS[1], S2[1]), "70.1\\,\\mathrm{mm^2}", pos="below right", size="small", gap=3)
    d.label(f(DAYS[2], S2[2]), "208\\,\\mathrm{mm^2}", pos="below right", size="small", gap=3)
    d.label(f(1.75, 80), "\\sigma^2 = \\sigma_0^2 + 2Dt", pos="right", size="small", gap=2)
    d.caption = "the width squared"
