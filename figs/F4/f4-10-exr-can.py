"""F4, Chapter 10, fig:bsl-exr-can. The short can of exr:bsl-finite-can, heated through its side and its ends.

a = 3.7 cm, H = 11.3 cm, D = 1.5e-7 m^2/s, from 70 °C in a retort at 121 °C. The gap to 121 °C is the long cylinder
of eq:bsl-cylinder-heat (30 modes) times the slab of Chapter 7 (4/(pi m) sin, 60 odd modes). (a) A cut through the
axis after 40 min, r from -3.7 to 3.7 cm and z from 0 to 11.3 cm: the rectangle in the strongest tint (121 °C at
the edges) and the isotherms at 118, 114, 110 and 106 °C each filled lighter, the centre (dot) at 104.4 °C
(asserted). (b) The centre against t from 0 to 100 min, the long cylinder dashed and the can accent; dots where each
reaches 115 °C, at 68.7 and 63.2 min (asserted), with a dotted line at 115 °C.
"""

import math

import numpy as np
from _f4_10 import _zeros, jn

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A, H, D, T0, TR = 3.7, 11.3, 1.5e-7, 70.0, 121.0
Z = _zeros(0, 30)
C = [2 / (j * float(jn(1, j))) for j in Z]


def cyl(r, sec):
    return sum(c * float(jn(0, j * abs(r) / A)) * math.exp(-j * j * D * sec / (A / 100) ** 2) for c, j in zip(C, Z))


def slab(z, sec):
    return sum(4 / (math.pi * m) * math.sin(m * math.pi * z / H)
               * math.exp(-(m * math.pi) ** 2 * D * sec / (H / 100) ** 2) for m in range(1, 121, 2))


def temp(r, z, minutes, ends=True):
    s = 60 * minutes
    return TR - (TR - T0) * cyl(r, s) * (slab(z, s) if ends else 1.0)


def reach(ends):
    lo, hi = 30.0, 90.0
    for _ in range(50):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if temp(0, H / 2, m, ends) < 115 else (lo, m)
    return 0.5 * (lo + hi)


TL, TC = reach(False), reach(True)
assert (round(TL, 1), round(TC, 1)) == (68.7, 63.2)
assert round(temp(0, H / 2, 40), 1) == 104.4
LEVELS = [(118, 0.55), (114, 0.68), (110, 0.8), (106, 0.9)]
TT = np.linspace(0, 100, 201)
CL = [temp(0, H / 2, t, False) if t > 0 else T0 for t in TT]
CC = [temp(0, H / 2, t, True) if t > 0 else T0 for t in TT]

ALT = ("(a) A cut through the axis of a can 7.4 centimetres wide and 11.3 centimetres tall after 40 minutes in the "
       "retort. Shades run from strong at the walls, top and bottom, at 121 degrees, through four nested oval "
       "isotherms at 118, 114, 110 and 106 degrees, to light at the centre, marked with a dot, at about 104 degrees. "
       "(b) The temperature at the centre against time from 0 to 100 minutes, for a long cylinder, dashed, and for "
       "the can, highlighted. The can runs a little above the cylinder and reaches 115 degrees at 63 minutes, the "
       "cylinder at 69 minutes; both are marked with dots on a dotted line at 115 degrees.")


@figure("f4-10-exr-can", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.6), alt=ALT)
def finite_can(a, b):
    a.path([(-A, 0), (A, 0), (A, H), (-A, H)], color="ink", width=style.CURVE, closed=True,
           fill=tint("accent", 0.4), layer=1)
    for lev, k in LEVELS:
        for line in ph.contour(lambda x, y: temp(x, y, 40), (-A, A, 0.0, H), lev, n=48):
            a.path(line, color="accent", width=style.CTRL, closed=True, fill=tint("accent", k), layer=1)
    a.point((0, H / 2), color="ink", r=1.8)
    a.label((0, H / 2), "104\\,^\\circ\\mathrm{C}", pos="below", size="small", gap=3, halo=True)
    a.label((A, H), "121\\,^\\circ\\mathrm{C}", pos="above", size="small", gap=2)
    a.caption = "after 40 min"

    f = ph.Frame(b, (0, 100), (60, 125), box=(0, 0, 2.9, 1.8))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 25, 50, 75, 100], yticks=[60, 80, 100, 120], grid=False)
    b.path([f(0, 115), f(100, 115)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve((TT, CL), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((TT, CC), color="accent")
    f.point(TL, 115.0, color="ink", r=1.8)
    f.point(TC, 115.0, color="accent", r=1.8)
    b.label(f(TC, 115.0), "63", pos="above left", size="small", gap=2.5)
    b.label(f(TL, 115.0), "69", pos="below right", size="small", gap=2.5)
    b.caption = "at the centre"
