"""E3, Chapter 11, fig:fop-gaussian. Two Gaussian beams and their spots in the focal plane of a lens, computed.

(a) The field g(x') = exp(-x'^2 / w^2) of beams with the radii w = 0.5 mm and w = 1.0 mm, for x' from -2 to 2 mm
    (w is the radius at which the irradiance falls to 1/e^2 of its value on the axis).
(b) Their irradiance in the focal plane of a lens of F = 200 mm in light of LAM = 650 nm, from eq:fop-gaussian,
    |G|^2 proportional to exp(-2 pi^2 w^2 f_x^2), against X = LAM F f_x (um) from -150 to 150, each in units of its
    own peak. The level 1/e^2 is dotted. It is reached at X = LAM F / (pi w) = 82.8 um for w = 0.5 mm and 41.4 um for
    w = 1.0 mm (asserted); these two points are marked on the right with their values 83 and 41, the radii of the
    spots in um. The wider beam gives the narrower spot. The beam of 0.5 mm is series1 (solid) and the beam of 1.0 mm
    series2 (dashed) in both panels; a key at the upper right of each panel names them.
"""

import math

import numpy as np

from _e3_11b import W, key
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, F = 650e-6, 200.0            # mm
WS = (0.5, 1.0)                   # mm
RAD = [LAM * F / (math.pi * w) * 1e3 for w in WS]      # um
assert [round(r, 1) for r in RAD] == [82.8, 41.4]
assert [round(r) for r in RAD] == [83, 41]
E2 = math.exp(-2)
STY = (("series1", "solid"), ("series2", "dashed"))
BOX = (0.0, 0.0, 3.0, 1.6)

ALT = ("Two graphs. (a) The field of two Gaussian beams against the distance x prime across the beam, from minus 2 "
       "to 2 millimetres: two bell curves with the peak 1, a narrow one for the radius w = 0.5 millimetres and a "
       "wide one for w = 1.0 millimetres. (b) Their irradiance in the focal plane of a lens of 200 millimetres in "
       "red light of 650 nanometres, against the distance X from the axis, from minus 150 to 150 micrometres, each "
       "in units of its own peak: again two bell curves, but now the beam of 0.5 millimetres gives the wide one and "
       "the beam of 1.0 millimetres the narrow one. A dotted line marks the level 1 over e squared; the wide curve "
       "crosses it at 83 micrometres and the narrow one at 41 micrometres.")


@figure("e3-11-gaussian", size=(W(1.0), 2.1), panels=2, share=False, alt=ALT)
def gaussian(a, b):
    names = [rf"w = {w:.1f}\ \mathrm{{mm}}" for w in WS]
    # ------------------------------------------------------------------------------------- (a) the fields
    xs = np.linspace(-2.0, 2.0, 801)
    f = ph.Frame(a, (-2.0, 2.0), (0, 1.0), box=BOX)
    f.axes(r"x'", "g", "mm", xticks=[-2, -1, 0, 1, 2], yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.12))
    for w, (col, dash) in zip(WS, STY, strict=True):
        f.curve((xs, np.exp(-xs ** 2 / w ** 2)), color=col, width=style.CURVE, dash=dash)
    key(a, 2.05, 1.5, [(col, dash, nm) for (col, dash), nm in zip(STY, names, strict=True)])
    a.caption = "the beams"
    # ------------------------------------------------------------------------------------- (b) the spots
    X = np.linspace(-150.0, 150.0, 1201)
    g = ph.Frame(b, (-150.0, 150.0), (0, 1.0), box=BOX)
    g.axes(r"X\;(\text{µm})", r"I/I_0", xticks=[-150, -100, -50, 0, 50, 100, 150], yticks=[0, 0.5, 1],
           grid=False, over=(0.2, 0.12))
    for r, (col, dash) in zip(RAD, STY, strict=True):
        g.curve((X, np.exp(-2 * X ** 2 / r ** 2)), color=col, width=style.CURVE, dash=dash)
    b.segment(g(-150, E2), g(150, E2), color="ink", width=style.CONSTR, dash="dotted")
    b.label(g(-150, E2), r"1/e^2", pos="above right", gap=1.5)
    for r in RAD:
        b.point(g(r, E2), r=1.6)
        b.label(g(r, E2), str(round(r)), pos="above right", gap=1.5)
    key(b, 2.05, 1.5, [(col, dash, nm) for (col, dash), nm in zip(STY, names, strict=True)])
    b.caption = "the spots"
